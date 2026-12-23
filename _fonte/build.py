#!/usr/bin/env python3
"""Caeli Zelo · gera index.html (PT) e en/index.html (EN). Versão no molde do site da Zelo, nas cores do site atual.

Rode:  python3 _fonte/build.py            (site final, indexável; preencha DOMINIO)
       python3 _fonte/build.py --previa   (prévia do GitHub Pages, com noindex)
Textos compartilhados em _fonte/dados.py; os desta versão estão em Z, abaixo. CSS e JS em assets/.
"""
import hashlib
import html
import json
import pathlib
import sys
import urllib.parse

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from dados import T, TRATAMENTOS, ICO, ICO_ABAS, GR_ICO, TEL, ZAP, ENDERECO, MAPS, MAPA_EMBED  # noqa: E402

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PREVIA = '--previa' in sys.argv
DOMINIO = 'https://cesteduardo.github.io/caeli-zelo' if PREVIA else '{{PREENCHER_DOMINIO}}'
# endereço do Apps Script da planilha de leads (vazio = o formulário só abre o WhatsApp). Ver seo/pendencias.md
PLANILHA = ''

# fotos de resultado por área: (id, legenda pt, legenda en, orientação do antes/depois)
AREAS = [
    ('harmonizacao', {'pt': 'Harmonização', 'en': 'Harmonization'}),
    ('estetica', {'pt': 'Estética', 'en': 'Cosmetic'}),
    ('restauracoes', {'pt': 'Restaurações', 'en': 'Restorations'}),
    ('implantes', {'pt': 'Implantes', 'en': 'Implants'}),
]
RESULTADOS = [
    ('477d1d', 'harmonizacao', 'Harmonização facial', 'Facial harmonization', 'ht'),
    ('5a0be2', 'harmonizacao', 'Lipo de papada', 'Double chin reduction', 'h'),
    ('1081a2', 'harmonizacao', 'Harmonização facial', 'Facial harmonization', 'h'),
    ('7cfa64', 'harmonizacao', 'Perfiloplastia', 'Profile harmonization', 'h'),
    ('305dc7', 'estetica', 'Estética dental', 'Cosmetic dentistry', 'h'),
    ('0cc716', 'harmonizacao', 'Preenchimento labial', 'Lip filler', 'v'),
    ('de994c', 'restauracoes', 'Restauração estética', 'Aesthetic restoration', 'h'),
    ('63b8aa', 'harmonizacao', 'Rinomodelação', 'Non-surgical rhinoplasty', 'h'),
    ('959efc', 'estetica', 'Facetas', 'Veneers', 'h'),
    ('062085', 'implantes', 'Implantes', 'Implants', ''),
    ('a49eba', 'harmonizacao', 'Aplicação de botox', 'Botox', 'h'),
    ('2fc278', 'restauracoes', 'Reabilitação do sorriso', 'Smile rehabilitation', 'h'),
    ('309553', 'estetica', 'Harmonização do sorriso', 'Smile harmonization', 'h'),
    ('22d56b', 'harmonizacao', 'Rinomodelação', 'Non-surgical rhinoplasty', 'h'),
    ('757a9c', 'estetica', 'Estética dental', 'Cosmetic dentistry', 'h'),
    ('089851', 'implantes', 'Implantes', 'Implants', ''),
    ('bf6a92', 'restauracoes', 'Restauração estética', 'Aesthetic restoration', 'h'),
    ('6ded49', 'harmonizacao', 'Preenchimento labial', 'Lip filler', ''),
    ('863d58', 'estetica', 'Estética dental', 'Cosmetic dentistry', 'h'),
    ('0df00e', 'restauracoes', 'Restauração estética', 'Aesthetic restoration', 'h'),
    ('96fb9e', 'harmonizacao', 'Lipo de papada', 'Double chin reduction', 'h'),
    ('f7b0c4', 'estetica', 'Facetas', 'Veneers', ''),
    ('8bcb48', 'implantes', 'Implantes', 'Implants', ''),
    ('90e61b', 'estetica', 'Facetas', 'Veneers', ''),
    ('27dacf', 'restauracoes', 'Restauração estética', 'Aesthetic restoration', 'v'),
    ('d8a609', 'estetica', 'Clareamento dental', 'Teeth whitening', ''),
    ('91cd5a', 'implantes', 'Implantes', 'Implants', ''),
    ('0d4b3b', 'estetica', 'Estética dental', 'Cosmetic dentistry', 'v'),
    ('e9fa47', 'restauracoes', 'Prótese dentária', 'Dental prosthesis', 'v'),
    ('7bda05', 'estetica', 'Clareamento dental', 'Teeth whitening', ''),
]
VISIVEIS = 10  # quantas aparecem antes do "Ver todos"

# faixa de fotos do topo: arquivo, proporção, enquadramento
FAIXA = [
    ('dra-retrato.webp', .6667, '50% 18%'), ('res/r-7cfa64.webp', .68, '50% 30%'), ('fachada.webp', 1.4, '50% 50%'),
    ('dra-sentada.webp', .6667, '50% 18%'), ('res/r-f7b0c4.webp', 1.08, '50% 50%'), ('res/r-63b8aa.webp', 1, '50% 50%'),
    ('res/r-a49eba.webp', 1.1, '50% 40%'),
]

# quem atende cada tratamento
QUEM = {'implantes': 'caio'}

Z = {
    'pt': {
        'eyebrow': 'Caeli · Perdizes, São Paulo/SP', 'status': 'Avaliação pelo WhatsApp',
        'lead': 'Estética, funcionalidade e autoestima em um só lugar. Odontologia geral, reabilitação, estética e harmonização facial, sempre com foco em resultados naturais.',
        'fatos': [('5000', '+', '.', 'atendimentos<br>realizados'), ('6', '', '', 'tratamentos<br>em um só lugar')],
        'cta_hero': 'Agendar minha avaliação', 'ver_trat': 'Ver tratamentos',
        'nav': [('sobre', 'Como funciona'), ('tratamentos', 'Tratamentos'), ('resultados', 'Resultados'), ('profissionais', 'Profissionais'), ('localizacao', 'Localização')],
        'inicio': 'Início', 'menu_abrir': 'Abrir menu', 'menu_fechar': 'Fechar menu',
        'sobre_eyebrow': 'Sobre a Dra. Eliete Germana',
        'sobre_lead': 'Com experiência em clínicas renomadas e mais de 5.000 atendimentos em toda a Grande São Paulo.',
        'sobre_lead2': 'Sorrisos que realmente transformam vidas.',
        'sobre_txt': 'Eliete Germana iniciou sua trajetória na odontologia ainda cedo, atuando como Auxiliar em Saúde Bucal, onde despertou sua paixão pelo cuidado com o sorriso. Hoje, como cirurgiã-dentista, atua nas áreas de odontologia geral, reabilitação e estética, e realiza pós-graduação em Harmonização Orofacial.',
        'como': 'Como funciona',
        'passos': [('Avaliação', 'atendimento humanizado'), ('Plano personalizado', 'foco em estética e naturalidade'), ('Tratamento', 'técnicas modernas, com conforto'), ('Acompanhamento', 'do início ao pós-tratamento')],
        'comecar': 'Começar pela avaliação',
        'trat_h': 'Tratamentos', 'trat_nota': 'Todo tratamento começa pela avaliação. Escolha uma área para ver os detalhes e casos reais.',
        'com_eliete': 'Com a Dra. Eliete Germana', 'com_caio': 'Com o Dr. Caio Freitas',
        'res_h': 'Resultados', 'todos': 'Todos', 'ver_todos': 'Ver todos os casos',
        'prof_h': 'Profissionais',
        'eliete_role': 'Cirurgiã-dentista · Odontologia geral, reabilitação e estética',
        'eliete_bio': 'Eliete Germana iniciou sua trajetória na odontologia ainda cedo, atuando como Auxiliar em Saúde Bucal, onde despertou sua paixão pelo cuidado com o sorriso. Hoje, como cirurgiã-dentista, atua nas áreas de odontologia geral, reabilitação e estética, sempre com foco em resultados naturais, funcionais e de alta qualidade. Com experiência em clínicas renomadas e mais de 5.000 atendimentos realizados em toda a Grande São Paulo, atualmente realiza pós-graduação em Harmonização Orofacial.',
        'eliete_tags': ['Estética dental', 'Harmonização facial', 'Restaurações', 'Cirurgias', 'Próteses'],
        'caio_role': 'Cirurgião-dentista parceiro · Implantodontia',
        'caio_tags': ['Implantes', 'Reabilitação oral', 'Planejamento digital'],
        'ver_perfil': 'Ver perfil', 'agendar_com': 'Agendar com {nome}',
        'loc_h': 'Localização', 'loc_nota': 'Em Perdizes, a 10 minutos da Praça Sílvio de Almeida.',
        'loc_end': 'Endereço', 'loc_cidade': 'Cidade', 'loc_tel': 'Telefone', 'loc_cidade_v': 'São Paulo/SP · 05013-001', 'loc_end_v': 'R. Cardoso de Almeida, 928, Perdizes',
        'rota': 'Abrir rota no Google Maps',
        'ag_h': 'Seu sorriso é seu cartão de visitas.', 'ag_em': 'Cuide dele com quem entende.',
        'ag_p': 'Agende sua avaliação na Caeli e receba um atendimento personalizado desde o primeiro contato.',
        'chamar': 'Chamar no WhatsApp', 'ligar': 'Ligar',
        'zap_msg': 'Olá! Gostaria de agendar uma avaliação na Caeli.',
        'zap_com': 'Olá! Gostaria de agendar uma avaliação com {nome} na Caeli.',
        'zap_trat': 'Olá! Gostaria de agendar uma avaliação de {trat} na Caeli.',
        'av_h': 'Avaliação', 'av_nota': 'Responda em um minuto e continue no WhatsApp, com a mensagem pronta.',
        'av_eb': 'Atendimento pelo WhatsApp', 'av_lado_h': 'Prefere falar direto com a clínica?',
        'av_lado_p': 'Chame no WhatsApp ou ligue. A avaliação é o primeiro passo de qualquer tratamento.',
        'f_quando': 'Quando você pretende começar?', 'quando': ['O quanto antes', 'Neste mês', 'Nos próximos meses', 'Só estou pesquisando'],
        'f_hora': 'Melhor horário para falarmos', 'horas': ['Manhã', 'Tarde', 'Noite'],
        'f_enviar': 'Enviar e abrir o WhatsApp', 'f_nota': 'Usamos seus dados só para falar com você sobre a avaliação.',
        'f_ok_h': 'Pronto!', 'f_ok_p': 'Abrimos o WhatsApp com a sua mensagem. Se ele não abriu,', 'f_ok_link': 'toque aqui.',
        'e_opcao': 'Escolha uma opção.',
        'zap_form': 'Olá! Vim pelo site e quero agendar uma avaliação na Caeli.\n\n*Nome:* {nome}\n*WhatsApp:* {tel}\n*Interesse:* {trat}\n*Quando quero começar:* {quando}\n*Melhor horário:* {hora}',
    },
    'en': {
        'eyebrow': 'Caeli · Perdizes, São Paulo, Brazil', 'status': 'Consultations via WhatsApp',
        'lead': 'Beauty, function and self-esteem in one place. General dentistry, rehabilitation, cosmetic dentistry and facial harmonization, always focused on natural results.',
        'fatos': [('5000', '', ',', 'patients<br>seen'), ('6', '', '', 'treatments<br>in one place')],
        'cta_hero': 'Book my consultation', 'ver_trat': 'See treatments',
        'nav': [('sobre', 'How it works'), ('tratamentos', 'Treatments'), ('resultados', 'Results'), ('profissionais', 'Team'), ('localizacao', 'Location')],
        'inicio': 'Home', 'menu_abrir': 'Open menu', 'menu_fechar': 'Close menu',
        'sobre_eyebrow': 'About Dr. Eliete Germana',
        'sobre_lead': 'Experience in renowned clinics and more than 5,000 patients seen across Greater São Paulo.',
        'sobre_lead2': 'Smiles that truly change lives.',
        'sobre_txt': 'Eliete Germana started in dentistry early, as an Oral Health Assistant, where her passion for caring for smiles was born. Today, as a dental surgeon, she works in general dentistry, rehabilitation and cosmetic dentistry, and is taking a postgraduate course in Orofacial Harmonization.',
        'como': 'How it works',
        'passos': [('Consultation', 'human, attentive care'), ('Personal plan', 'focus on natural beauty'), ('Treatment', 'modern techniques, with comfort'), ('Follow-up', 'from the first visit to aftercare')],
        'comecar': 'Start with a consultation',
        'trat_h': 'Treatments', 'trat_nota': 'Every treatment starts with a consultation. Choose an area to see the details and real cases.',
        'com_eliete': 'With Dr. Eliete Germana', 'com_caio': 'With Dr. Caio Freitas',
        'res_h': 'Results', 'todos': 'All', 'ver_todos': 'See all cases',
        'prof_h': 'Team',
        'eliete_role': 'Dental surgeon · General, restorative and cosmetic dentistry',
        'eliete_bio': 'Eliete Germana started in dentistry early, as an Oral Health Assistant, where her passion for caring for smiles was born. Today, as a dental surgeon, she works in general dentistry, rehabilitation and cosmetic dentistry, always focused on natural, functional, high-quality results. With experience in renowned clinics and more than 5,000 patients seen across Greater São Paulo, she is currently taking a postgraduate course in Orofacial Harmonization.',
        'eliete_tags': ['Cosmetic dentistry', 'Facial harmonization', 'Restorations', 'Oral surgery', 'Prostheses'],
        'caio_role': 'Partner dental surgeon · Implant dentistry',
        'caio_tags': ['Implants', 'Oral rehabilitation', 'Digital planning'],
        'ver_perfil': 'View profile', 'agendar_com': 'Book with {nome}',
        'loc_h': 'Location', 'loc_nota': 'In Perdizes, 10 minutes from Praça Sílvio de Almeida.',
        'loc_end': 'Address', 'loc_cidade': 'City', 'loc_tel': 'Phone', 'loc_cidade_v': 'São Paulo, SP · 05013-001', 'loc_end_v': 'R. Cardoso de Almeida, 928, Perdizes',
        'rota': 'Get directions on Google Maps',
        'ag_h': 'Your smile is your calling card.', 'ag_em': 'Trust it to someone who knows.',
        'ag_p': 'Book your consultation at Caeli and get personal care from the very first contact.',
        'chamar': 'Chat on WhatsApp', 'ligar': 'Call',
        'zap_msg': 'Hello! I would like to book a consultation at Caeli.',
        'zap_com': 'Hello! I would like to book a consultation with {nome} at Caeli.',
        'zap_trat': 'Hello! I would like to book a {trat} consultation at Caeli.',
        'av_h': 'Consultation', 'av_nota': 'Answer in a minute and continue on WhatsApp, with your message ready.',
        'av_eb': 'Care via WhatsApp', 'av_lado_h': 'Rather talk to the clinic directly?',
        'av_lado_p': 'Message us on WhatsApp or call. A consultation is the first step of every treatment.',
        'f_quando': 'When would you like to start?', 'quando': ['As soon as possible', 'This month', 'In the next few months', 'Just researching'],
        'f_hora': 'Best time to reach you', 'horas': ['Morning', 'Afternoon', 'Evening'],
        'f_enviar': 'Send and open WhatsApp', 'f_nota': 'We only use your details to talk to you about your consultation.',
        'f_ok_h': 'Done!', 'f_ok_p': 'We opened WhatsApp with your message. If it did not open,', 'f_ok_link': 'tap here.',
        'e_opcao': 'Please choose an option.',
        'zap_form': 'Hello! I found you on the website and would like to book a consultation at Caeli.\n\n*Name:* {nome}\n*WhatsApp:* {tel}\n*Interest:* {trat}\n*When I would like to start:* {quando}\n*Best time:* {hora}',
    },
}

# Título de especialista: só ligue (True) depois que a especialidade em Harmonização Orofacial estiver
# registrada no CRO-SP. Concluir a pós não basta; anunciar especialidade sem o registro é infração ética (CFO).
ESPECIALISTA = True
if ESPECIALISTA:
    for _lg, _troca in {
        'pt': [('atualmente realiza pós-graduação em Harmonização Orofacial.', 'é especialista em Harmonização Orofacial.'),  # a mais longa primeiro
               ('e realiza pós-graduação em Harmonização Orofacial.', 'e é especialista em Harmonização Orofacial.')],
        'en': [('and is taking a postgraduate course in Orofacial Harmonization.', 'and is a specialist in Orofacial Harmonization.'),
               ('she is currently taking a postgraduate course in Orofacial Harmonization.', 'she is a specialist in Orofacial Harmonization.')],
    }.items():
        for _k in ('sobre_txt', 'eliete_bio'):
            for _de, _para in _troca:
                Z[_lg][_k] = Z[_lg][_k].replace(_de, _para)
        assert not any(x in Z[_lg][_k] for _k in ('sobre_txt', 'eliete_bio') for x in ('pós-graduação', 'postgraduate')), 'texto da pós mudou: ajuste as trocas'


def _logo(nome):
    svg = (pathlib.Path(__file__).resolve().parent / nome).read_text(encoding='utf-8')
    return svg.replace('fill="var(--ouro, #D1A541)"', 'class="ouro" fill="#D1A541"').replace('role="img" aria-label="Caeli"', 'aria-hidden="true" focusable="false"').replace('role="img" aria-label="Caeli Odontologia e Estética"', 'aria-hidden="true" focusable="false"')


LOGO_H = _logo('logo-inline-horizontal.svg')
LOGO_V = _logo('logo-inline-vertical.svg')

LAZY = ' loading="lazy"'


def _medidas():
    """largura e altura das fotos grandes (r-*.webp), para o visor abrir já no tamanho final"""
    arquivos = sorted((RAIZ / 'assets/img/res').glob('r-*.webp'))
    try:
        from PIL import Image
        medidas = {}
        for a in arquivos:
            with Image.open(a) as im:
                medidas[a.stem[2:]] = im.size
        return medidas
    except ImportError:  # sem Pillow, usa o ImageMagick
        import subprocess
        out = subprocess.run(['magick', 'identify', '-format', '%t %w %h\\n', *map(str, arquivos)],
                             capture_output=True, text=True, check=True).stdout
        return {l.split()[0][2:]: (int(l.split()[1]), int(l.split()[2])) for l in out.splitlines() if l.strip()}


MEDIDAS = _medidas()


def _faixa():
    """cópias leves das fotos da faixa do topo (exibidas com no máximo 400 px de altura, sempre em movimento: 640 px bastam)"""
    from PIL import Image
    pasta = RAIZ / 'assets/img/faixa'
    pasta.mkdir(exist_ok=True)
    for arq, _, _ in FAIXA:
        origem, destino = RAIZ / 'assets/img' / arq, pasta / pathlib.Path(arq).name
        if destino.exists() and destino.stat().st_mtime >= origem.stat().st_mtime:
            continue
        with Image.open(origem) as im:
            im = im.convert('RGB')
            if im.height > 640:
                im = im.resize((round(im.width * 640 / im.height), 640), Image.LANCZOS)
            im.save(destino, 'WEBP', quality=72, method=6)


_faixa()


def _miniaturas():
    """res/m-<id>.webp: miniatura de 360 px no lado menor, para telas comuns (a t-, de 560 px, fica para as retina)"""
    from PIL import Image
    larguras = {}
    for origem in sorted((RAIZ / 'assets/img/res').glob('t-*.webp')):
        destino = origem.with_name('m-' + origem.name[2:])
        with Image.open(origem) as im:
            s = 360 / min(im.size)
            menor = (round(im.width * s), round(im.height * s))
            larguras[origem.stem[2:]] = min(im.size)
            if not destino.exists() or destino.stat().st_mtime < origem.stat().st_mtime:
                im.convert('RGB').resize(menor, Image.LANCZOS).save(destino, 'WEBP', quality=80, method=6)
    return larguras


MINI = _miniaturas()


def versao(arq):
    """endereço do CSS/JS com o resumo do conteúdo: mudou o arquivo, o navegador busca de novo"""
    return f'{arq}?v={hashlib.md5((RAIZ / arq).read_bytes()).hexdigest()[:8]}'

SETA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'


def e(s):
    return html.escape(s, quote=True)


def zap(txt):
    return f'https://wa.me/{ZAP}?text=' + urllib.parse.quote(txt)


# largura exibida das miniaturas (quadradas: o "w" do srcset é o lado menor da foto)
TAM_RES = '(max-width:640px) 78vw, (max-width:900px) 31vw, (max-width:1180px) 23vw, 250px'
TAM_FICHA = '(max-width:640px) 46vw, 180px'


def foto(fid, ori, leg, t, r, grupo, extra=''):
    tags = (f'<span class="tag tag--a tag--{ori}">{t["antes"]}</span><span class="tag tag--d tag--{ori}">{t["depois"]}</span>') if ori else ''
    w, h = MEDIDAS.get(fid, (1080, 1080))
    return (f'<button type="button" class="foto" data-lb="{grupo}" data-src="{r}assets/img/res/r-{fid}.webp" data-w="{w}" data-h="{h}" data-ori="{ori}" data-leg="{e(leg)}" aria-label="{t["ampliar"]}: {e(leg)}"{extra}>'
            f'<img src="{r}assets/img/res/t-{fid}.webp" srcset="{r}assets/img/res/m-{fid}.webp 360w, {r}assets/img/res/t-{fid}.webp {MINI[fid]}w" sizes="{TAM_RES if grupo == "res" else TAM_FICHA}" alt="{e(leg)}" loading="lazy" decoding="async">{tags}</button>')


def pagina(lg):
    t, z = T[lg], Z[lg]
    r = t['raiz']
    url = f'{DOMINIO}/' + ('en/' if lg == 'en' else '')
    url_pt, url_en = f'{DOMINIO}/', f'{DOMINIO}/en/'
    zap_geral = zap(z['zap_msg'])

    nav = ''.join(f'<a href="#{i}" data-secao="{i}">{e(n)}</a>' for i, n in z['nav'])
    drawer = ''.join(f'<a class="dlink" href="#{i}" data-secao="{i}" style="--k:{k}"><i>{k + 1:02d}</i>{e(n)}{SETA}</a>' for k, (i, n) in enumerate(z['nav']))
    tema = (f'<button type="button" class="tema" role="switch" aria-checked="false" aria-label="{e(t["tema_rot"])}" data-tema '
            f'data-claro="{e(t["tema_claro"])}" data-escuro="{e(t["tema_escuro"])}">'
            f'<span class="tema__trilho"><span class="tema__ico tema__ico--sol">{ICO["sol"]}</span><span class="tema__ico tema__ico--lua">{ICO["lua"]}</span>'
            f'<span class="tema__bola"></span></span></button>')
    outra_lang = 'en' if lg == 'pt' else 'pt-BR'
    idioma = f'<a class="idioma" href="{t["outra"]}" hreflang="{outra_lang}" lang="{outra_lang}" aria-label="{e(t["outra_nome"])}">{t["outra_rot"]}</a>'

    faixa = ''.join(f'<div class="mq__item" style="--r:{p}"><img src="{r}assets/img/faixa/{pathlib.Path(arq).name}" alt="" decoding="async"{LAZY if k > 1 else ""} style="object-position:{pos}"></div>' for k, (arq, p, pos) in enumerate(FAIXA))
    fatos = ''.join(f'<div><b data-conta="{n}" data-pre="{pre}" data-mil="{mil}">{pre}{int(n):,}'.replace(',', mil or ',') + f'</b>{txt}</div>' for n, pre, mil, txt in z['fatos'])
    passos = ''.join(f'<li class="reveal"><i>{k + 1:02d}</i><b>{e(a)}</b><span>{e(b)}</span></li>' for k, (a, b) in enumerate(z['passos']))

    # índice de tratamentos + fichas
    linhas, fichas = [], []
    for k, tr in enumerate(TRATAMENTOS):
        c = tr[lg]
        quem = z['com_caio'] if QUEM.get(tr['id']) == 'caio' else z['com_eliete']
        linhas.append(
            f'<button type="button" class="index__row reveal" data-abre="d-{tr["id"]}" aria-haspopup="dialog"><span class="index__num">{k + 1:02d}</span>'
            f'<span class="index__name">{e(c["titulo"])}</span><span class="index__desc">{e(c["resumo"])}<span class="index__who">{quem}</span></span>'
            f'<span class="index__arrow" aria-hidden="true">{SETA}</span></button>')
        fotos = ''.join(foto(fid, ori, c['titulo'], t, r, 'd-' + tr['id']) for fid, ori in tr['fotos'])
        caio = ''
        if tr.get('caio'):
            caio = (f'<div class="caio"><img class="caio__foto" src="{r}assets/img/dr-caio.webp" alt="{e(t["alt_caio"])}" width="838" height="1045" loading="lazy">'
                    f'<div><p class="caio__rot">{e(t["caio_rot"])}</p><h4>{e(t["caio_nome"])}</h4><p class="caio__cro">{e(t["caio_cro"])}</p>'
                    + ''.join(f'<p>{e(p)}</p>' for p in t['caio_txt']) + '</div></div>')
        fichas.append(
            f'<dialog class="dlg" id="d-{tr["id"]}" aria-labelledby="d-{tr["id"]}-t">'
            f'<div class="dlg__cab"><div><p class="dlg__num">{k + 1:02d} · {quem}</p><h3 id="d-{tr["id"]}-t">{e(c["titulo"])}</h3></div>'
            f'<button type="button" class="round" data-fecha aria-label="{t["fechar"]}">{ICO["x"]}</button></div>'
            f'<div class="dlg__corpo">'
            + ''.join(f'<p>{e(p)}</p>' for p in c['texto'])
            + f'<h4>{t["proc"]}</h4><ul class="lista">' + ''.join(f'<li>{e(i)}</li>' for i in c['lista']) + '</ul>'
            + caio
            + f'<h4>{t["casos"]}</h4><div class="grade-fotos">{fotos}</div>'
            + f'<a class="btn btn--ink btn--cheio" href="{zap(z["zap_trat"].replace("{trat}", c["titulo"].lower()))}" target="_blank" rel="noopener">{ICO["zap"]}{t["cta"]}</a>'
            f'</div><div class="dlg__pe"><span>{t["dlg_dica"]}</span><kbd>{t["esc"]}</kbd></div></dialog>')

    # resultados com filtros
    filtros = f'<button type="button" aria-pressed="true" data-f="all">{z["todos"]}</button>' + ''.join(
        f'<button type="button" aria-pressed="false" data-f="{a}">{e(n[lg])}</button>' for a, n in AREAS)
    res = ''.join(
        f'<li class="res reveal" data-area="{area}"{" data-extra" if k >= VISIVEIS else ""}>'
        f'{foto(fid, ori, leg_pt if lg == "pt" else leg_en, t, r, "res")}<span class="res__leg">{e(leg_pt if lg == "pt" else leg_en)}</span></li>'
        for k, (fid, area, leg_pt, leg_en, ori) in enumerate(RESULTADOS))

    # profissionais
    def prof(pid, nome, cro, role, foto_arq, w, h, bio, tags, pos):
        return (f'<article class="doc reveal" tabindex="0" role="button" aria-haspopup="dialog" data-abre="p-{pid}">'
                f'<span class="doc__photo"><img src="{r}assets/img/{foto_arq}" alt="{e(nome)}" width="{w}" height="{h}" loading="lazy" style="object-position:{pos}"></span>'
                f'<div class="doc__txt"><p class="doc__cro">{cro}</p><h3 class="doc__name">{e(nome)}</h3><p class="doc__role">{e(role)}</p>'
                f'<ul class="chips">' + ''.join(f'<li>{e(x)}</li>' for x in tags) + '</ul>'
                f'<span class="doc__mais">{z["ver_perfil"]}<span class="index__arrow" aria-hidden="true">{SETA}</span></span></div></article>'), (
                f'<dialog class="dlg dlg--perfil" id="p-{pid}" aria-labelledby="p-{pid}-t">'
                f'<div class="perfil"><div class="perfil__foto"><img src="{r}assets/img/{foto_arq}" alt="{e(nome)}" loading="lazy" style="object-position:{pos}"></div>'
                f'<div class="perfil__corpo"><button type="button" class="round perfil__x" data-fecha aria-label="{t["fechar"]}">{ICO["x"]}</button>'
                f'<p class="doc__cro">{cro}</p><h3 id="p-{pid}-t">{e(nome)}</h3><p class="perfil__role">{e(role)}</p>'
                + ''.join(f'<p class="perfil__bio">{e(p)}</p>' for p in bio)
                + '<ul class="chips">' + ''.join(f'<li>{e(x)}</li>' for x in tags) + '</ul>'
                f'<a class="btn btn--ink" href="{zap(z["zap_com"].replace("{nome}", nome))}" target="_blank" rel="noopener">{ICO["zap"]}{e(z["agendar_com"].replace("{nome}", nome))}</a>'
                f'</div></div><div class="dlg__pe"><span>{e(role)}</span><kbd>{t["esc"]}</kbd></div></dialog>')

    eliete_nome = 'Dra. Eliete Germana' if lg == 'pt' else 'Dr. Eliete Germana'
    d1, p1 = prof('eliete', eliete_nome, 'CRO 160065', z['eliete_role'], 'dra-sentada.webp', 800, 1200, [z['eliete_bio']], z['eliete_tags'], '50% 22%')
    d2, p2 = prof('caio', t['caio_nome'], 'CRO 153891', z['caio_role'], 'dr-caio.webp', 838, 1045, t['caio_txt'], z['caio_tags'], '50% 30%')

    def opcoes(nome, rotulo, itens):
        ops = ''.join(f'<label class="opcao"><input type="radio" name="{nome}" value="{e(o)}"><span>{e(o)}</span></label>' for o in itens)
        return (f'<fieldset class="campo campo--opcoes" aria-describedby="e-{nome}"><legend>{e(rotulo)}</legend>'
                f'<div class="opcoes" data-n="{len(itens)}">{ops}</div><p class="erro" id="e-{nome}" aria-live="polite"></p></fieldset>')

    nav_rod = ''.join(f'<li><a href="#{i}">{e(n)}</a></li>' for i, n in z['nav'])

    ld = {
        '@context': 'https://schema.org', '@type': 'Dentist', 'name': 'Caeli', 'description': t['desc'], 'url': url,
        'image': f'{DOMINIO}/assets/img/og.jpg', 'telephone': '+55 11 92113-7835',
        'address': {'@type': 'PostalAddress', 'streetAddress': 'R. Cardoso de Almeida, 928', 'addressLocality': 'São Paulo',
                    'addressRegion': 'SP', 'postalCode': '05013-001', 'addressCountry': 'BR'},
        'employee': [{'@type': 'Person', 'name': 'Eliete Germana', 'jobTitle': 'Cirurgiã-dentista'},
                     {'@type': 'Person', 'name': 'Caio Freitas', 'jobTitle': 'Cirurgião-dentista'}],
        'availableService': [{'@type': 'MedicalProcedure', 'name': tr[lg]['titulo']} for tr in TRATAMENTOS],
    }
    robots = '<meta name="robots" content="noindex, nofollow">' if PREVIA else '<meta name="robots" content="index, follow, max-image-preview:large">'
    tx = {k: t[k] for k in ('ant', 'prox', 'fechar', 'e_nome', 'e_tel')}
    tx.update({k: z[k] for k in ('menu_abrir', 'menu_fechar', 'inicio', 'e_opcao', 'zap_form')})
    tx.update({'zap': ZAP, 'idioma': lg})

    return f'''<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
{robots}
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="pt-BR" href="{url_pt}">
<link rel="alternate" hreflang="en" href="{url_en}">
<link rel="alternate" hreflang="x-default" href="{url_pt}">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#14110e" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Caeli">
<meta property="og:locale" content="{t['og_locale']}">
<meta property="og:title" content="{e(t['title'])}">
<meta property="og:description" content="{e(t['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMINIO}/assets/img/og.jpg">
<meta property="og:image:width" content="1000">
<meta property="og:image:height" content="525">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{r}assets/img/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{r}assets/img/apple-touch-icon.png">
<link rel="preload" href="{r}assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}{versao("assets/css/style.css")}">
<script>try{{if(localStorage.getItem('caeli-zelo-tema')==='escuro')document.documentElement.dataset.tema='escuro'}}catch(_){{}}</script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body class="no-js">
<a class="pular" href="#conteudo">{t['pular']}</a>

<header class="topbar" id="topbar">
  <div class="island">
    <a class="brand" href="#top" aria-label="Caeli">{LOGO_H}</a>
    <nav class="nav liquido" aria-label="{t['rod_nav']}"><span class="gota" aria-hidden="true"></span>{nav}</nav>
    <span class="now" aria-hidden="true"><span id="nowLabel">{z['inicio']}</span></span>
    <div class="top-actions">
      {idioma}{tema}
      <a class="btn btn--ink top-cta" href="{zap_geral}" target="_blank" rel="noopener">{t['agendar_curto']}</a>
      <button class="menu-btn" id="menuBtn" type="button" aria-label="{z['menu_abrir']}" aria-expanded="false" aria-controls="drawer"><span></span></button>
    </div>
  </div>
</header>
<div class="scrim" id="scrim"></div>
<nav class="drawer" id="drawer" aria-label="Menu">
  {drawer}
  <div class="dacts">
    <a class="btn btn--soft" href="{t['outra']}" hreflang="{outra_lang}" lang="{outra_lang}">{e(t['outra_nome'])}</a>
    <a class="btn btn--ink" href="{zap_geral}" target="_blank" rel="noopener">{t['agendar_curto']}</a>
  </div>
</nav>

<main id="conteudo">
<header class="hero wrap" id="top" data-name="{z['inicio']}">
  <div class="hero__fundo" aria-hidden="true"><img src="{r}assets/img/fachada-fundo.webp" alt="" width="420" height="299" fetchpriority="low" decoding="async"></div>
  <div class="hero__top reveal">
    <p class="eyebrow">{z['eyebrow']}</p>
    <span class="status"><i></i>{z['status']}</span>
  </div>
  <h1 class="reveal">{t['h1']} <em>{t['h1_em']}</em></h1>
  <div class="hero__foot reveal">
    <p class="hero__lead">{z['lead']}</p>
    <div class="hero__facts">{fatos}</div>
  </div>
  <div class="hero__actions reveal">
    <a class="btn btn--ink" href="{zap_geral}" target="_blank" rel="noopener">{z['cta_hero']}</a>
    <a class="btn btn--soft" href="#tratamentos">{z['ver_trat']}</a>
  </div>
</header>

<div class="mq reveal" aria-hidden="true"><div class="mq__track">{faixa}</div></div>

<section class="section wrap" id="sobre" data-name="{z['nav'][0][1]}">
  <div class="about">
    <div class="card about__card reveal">
      <p class="eyebrow">{z['sobre_eyebrow']}</p>
      <p class="about__lead">{z['sobre_lead']} <span>{z['sobre_lead2']}</span></p>
      <p class="small">{z['sobre_txt']}</p>
      <p class="about__assina"><img src="{r}assets/img/dra-rosto-160.webp" width="160" height="160" alt="" loading="lazy" decoding="async"><span><b>{eliete_nome}</b>{e(z['eliete_role'].split(' · ')[0])} · CRO 160065</span></p>
    </div>
    <div class="about__lado">
      <div class="card steps reveal">
        <h4>{z['como']}</h4>
        <ol class="services">{passos}</ol>
        <a class="btn btn--ink" href="{zap_geral}" target="_blank" rel="noopener">{z['comecar']}</a>
      </div>
      <figure class="about__foto reveal"><img src="{r}assets/img/atendimento-quadro.webp" alt="{e(t['alt_1'])}" width="488" height="557" loading="lazy" decoding="async"></figure>
    </div>
  </div>
</section>

<section class="section wrap" id="tratamentos" data-name="{z['nav'][1][1]}">
  <div class="section__head">
    <h2 class="reveal">{z['trat_h']}<sup>{len(TRATAMENTOS):02d}</sup></h2>
    <p class="head__note reveal">{z['trat_nota']}</p>
  </div>
  <div class="index liquido"><span class="gota" aria-hidden="true"></span>{''.join(linhas)}</div>
</section>

<section class="section wrap" id="resultados" data-name="{z['nav'][2][1]}">
  <div class="section__head">
    <h2 class="reveal">{z['res_h']}<sup id="resCount">{len(RESULTADOS):02d}</sup></h2>
    <div class="filters liquido reveal" role="group" aria-label="{z['res_h']}"><span class="gota" aria-hidden="true"></span>{filtros}</div>
  </div>
  <div class="galeria" data-galeria>
    <ul class="galeria__grade" tabindex="0">{res}</ul>
    <div class="galeria__setas">
      <button type="button" class="round" data-ant aria-label="{t['ant']}">{ICO['ant']}</button>
      <button type="button" class="round" data-prox aria-label="{t['prox']}">{ICO['prox']}</button>
    </div>
    <button type="button" class="btn btn--soft galeria__mais" data-mais>{z['ver_todos']}</button>
  </div>
</section>

<section class="section wrap" id="profissionais" data-name="{z['nav'][3][1]}">
  <div class="section__head">
    <h2 class="reveal">{z['prof_h']}<sup>02</sup></h2>
  </div>
  <div class="docs">{d1}{d2}</div>
</section>

<section class="section wrap" id="avaliacao" data-name="{z['av_h']}">
  <div class="section__head">
    <h2 class="reveal">{z['av_h']}</h2>
    <p class="head__note reveal">{z['av_nota']}</p>
  </div>
  <div class="qualif">
    <aside class="card qualif__lado reveal">
      <p class="eyebrow">{z['av_eb']}</p>
      <p class="qualif__lead">{z['av_lado_h']}</p>
      <p class="small">{z['av_lado_p']}</p>
      <div class="qualif__acoes">
        <a class="btn btn--ink" href="{zap_geral}" target="_blank" rel="noopener">{ICO['zap']}{z['chamar']}</a>
        <a class="btn btn--soft" href="tel:+5511921137835">{z['ligar']} · {TEL}</a>
      </div>
    </aside>
    <form class="card form reveal" id="form" novalidate data-planilha="{PLANILHA}">
      <div class="form__prog" aria-hidden="true"><i></i></div>
      <div class="form__linha">
        <div class="campo"><label for="f-nome">{t['f_nome']}</label>
          <input id="f-nome" name="nome" type="text" autocomplete="name" maxlength="80" placeholder="{e(t['f_nome_ph'])}" required aria-describedby="e-nome">
          <p class="erro" id="e-nome" aria-live="polite"></p></div>
        <div class="campo"><label for="f-tel">{t['f_tel']}</label>
          <input id="f-tel" name="whatsapp" type="tel" autocomplete="tel-national" inputmode="numeric" maxlength="16" placeholder="{e(t['f_tel_ph'])}" required aria-describedby="e-tel">
          <p class="erro" id="e-tel" aria-live="polite"></p></div>
      </div>
      {opcoes('trat', t['f_trat'], [tr[lg]['titulo'] for tr in TRATAMENTOS] + [t['f_outro']])}
      {opcoes('quando', z['f_quando'], z['quando'])}
      {opcoes('hora', z['f_hora'], z['horas'])}
      <button class="btn btn--ink btn--cheio form__enviar" type="submit">{ICO['zap']}{z['f_enviar']}</button>
      <p class="form__nota">{z['f_nota']}</p>
      <p class="form__ok" role="status" hidden><b>{z['f_ok_h']}</b> {z['f_ok_p']} <a data-zap-ok href="{zap_geral}" target="_blank" rel="noopener">{z['f_ok_link']}</a></p>
    </form>
  </div>
</section>

<section class="section wrap" id="localizacao" data-name="{z['nav'][4][1]}">
  <div class="section__head">
    <h2 class="reveal">{z['loc_h']}</h2>
    <p class="head__note reveal">{z['loc_nota']}</p>
  </div>
  <div class="loc">
    <div class="card loc__info reveal">
      <ul class="services">
        <li><b>{z['loc_end']}</b><span>{z['loc_end_v']}</span></li>
        <li><b>{z['loc_cidade']}</b><span>{z['loc_cidade_v']}</span></li>
        <li><b>{z['loc_tel']}</b><span><a href="tel:+5511921137835">{TEL}</a></span></li>
        <li><b>WhatsApp</b><span><a href="{zap_geral}" target="_blank" rel="noopener">{TEL}</a></span></li>
      </ul>
      <a class="btn btn--ink" href="{MAPS}" target="_blank" rel="noopener">{z['rota']}</a>
    </div>
    <div class="loc__map reveal"><iframe title="{e(t['mapa_tit'])}" src="{MAPA_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
  </div>

  <div class="contact reveal" id="agendar">
    <p class="contact__marca" aria-label="Caeli">{LOGO_H}</p>
    <h2>{z['ag_h']} <em>{z['ag_em']}</em></h2>
    <div class="contact__row">
      <p>{z['ag_p']}</p>
      <div class="links">
        <a class="btn btn--gold" href="{zap_geral}" target="_blank" rel="noopener">{ICO['zap']}{z['chamar']}</a>
        <a class="btn" href="tel:+5511921137835">{z['ligar']}</a>
      </div>
    </div>
  </div>
</section>
</main>

<footer class="foot">
  <div class="wrap">
    <div class="foot__topo">
      <a class="foot__logo" href="#top" aria-label="Caeli">{LOGO_V}</a>
      <p class="foot__desc">{t['rod_desc']}</p>
    </div>
    <nav class="foot__nav" aria-label="{t['rod_nav']}"><ul>{nav_rod}</ul></nav>
    <ul class="foot__contato" aria-label="{t['rod_contato']}">
      <li><a href="{zap_geral}" target="_blank" rel="noopener">{ICO['zap']}WhatsApp {TEL}</a></li>
      <li><a href="{MAPS}" target="_blank" rel="noopener">{e(ENDERECO)}</a></li>
    </ul>
    <p class="foot__resp">{t['rod_resp']}</p>
    <div class="foot__base">
      <span>{t['direitos']}</span>
      <span class="credito">{t['credito']} <a href="https://grbrands.com.br" target="_blank" rel="noopener">{GR_ICO}<b>GR Brands</b><i>.</i></a></span>
    </div>
  </div>
</footer>

{''.join(fichas)}{p1}{p2}

<dialog class="lb" id="lb" aria-label="{t['ampliar']}">
  <div class="lb__cab"><span class="lb__leg" data-lb-leg></span><span class="lb__num" data-lb-num></span><button type="button" class="round" data-fecha aria-label="{t['fechar']}">{ICO['x']}</button></div>
  <div class="lb__palco"><button type="button" class="round lb__ant" data-lb-ant aria-label="{t['ant']}">{ICO['ant']}</button>
    <figure class="lb__fig"><img alt="" data-lb-img><span class="tag tag--a" data-lb-a>{t['antes']}</span><span class="tag tag--d" data-lb-d>{t['depois']}</span></figure>
    <button type="button" class="round lb__prox" data-lb-prox aria-label="{t['prox']}">{ICO['prox']}</button></div>
  <div class="dlg__pe"><span class="so-mouse">{t['lb_dica']}</span><span class="so-toque">{t['lb_dica_toque']}</span><kbd>{t['esc']}</kbd></div>
</dialog>

<script>window.CAELI={json.dumps(tx, ensure_ascii=False)};</script>
<script src="{r}{versao("assets/js/main.js")}" defer></script>
</body>
</html>
'''


# ---------------------------------------------------------------- links (bio do Instagram), no molde da página de links do Fuji
def _ic(d):
    return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'


LK_ICO = {
    'form': _ic('<rect x="5" y="4" width="14" height="17" rx="2.5"/><path d="M9 4.5V3h6v1.5M9 10h6M9 14h6M9 18h3"/>'),
    'tel': _ic('<path d="M6.6 3.5h2.6l1.4 4-2 1.3a11 11 0 0 0 6.6 6.6l1.3-2 4 1.4v2.6a2 2 0 0 1-2.2 2A17 17 0 0 1 4.6 5.7a2 2 0 0 1 2-2.2Z"/>'),
    'dente': _ic('<path d="M12 5.2C10.4 4 8.6 3.6 7 4 4.6 4.7 3.8 7.4 4.6 10.2c.5 1.8 1 3.4 1.2 5.6.3 2.6.9 4.2 2 4.2 1.4 0 1.5-2.5 2.2-4.4.4-1 1.2-1.4 2-1.4s1.6.4 2 1.4c.7 1.9.8 4.4 2.2 4.4 1.1 0 1.7-1.6 2-4.2.2-2.2.7-3.8 1.2-5.6.8-2.8 0-5.5-2.4-6.2-1.6-.4-3.4 0-5 1.2Z"/>'),
    'fotos': _ic('<rect x="3.5" y="5" width="17" height="14" rx="2.5"/><circle cx="9" cy="10" r="1.6"/><path d="m20 16-4.5-4.5L7 19"/>'),
    'pessoas': _ic('<circle cx="9" cy="8.5" r="3.2"/><path d="M3.5 19.5c.6-3.2 2.8-5 5.5-5s4.9 1.8 5.5 5"/><circle cx="16.8" cy="9.5" r="2.5"/><path d="M15.6 14.6c2.6-.3 4.6 1.3 5 4.4"/>'),
    'pino': _ic('<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11Z"/><circle cx="12" cy="10" r="2.3"/>'),
    'globo': _ic('<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.4 2.4 3.6 5.2 3.6 8.5s-1.2 6.1-3.6 8.5c-2.4-2.4-3.6-5.2-3.6-8.5s1.2-6.1 3.6-8.5Z"/>'),
    'seta': _ic('<path d="M5 12h14M13 6l6 6-6 6"/>'),
}

LK = {
    'pt': {
        'titulo': 'Caeli · Links', 'desc': 'Todos os links da Caeli: agendar pelo WhatsApp, formulário de avaliação, tratamentos, resultados e como chegar.',
        'bio': 'Odontologia e harmonização facial<br>Perdizes, São Paulo/SP',
        'redes': 'Contato', 'destaque': 'Destaque', 'dest_b': 'Avaliação personalizada', 'dest_em': 'Responda em um minuto e fale no WhatsApp',
        'g_agendar': 'Agendar', 'zap_b': 'Agendar pelo WhatsApp', 'form_b': 'Formulário de avaliação', 'form_s': 'Conte o que procura e siga no WhatsApp',
        'ligar_b': 'Ligar para a clínica',
        'g_trat': 'Tratamentos', 'g_clinica': 'A Caeli', 'site_b': 'Site da Caeli', 'site_s': 'Conheça a clínica',
        'res_b': 'Resultados', 'res_s': 'Casos reais de antes e depois', 'prof_b': 'Profissionais', 'prof_s': 'Dra. Eliete Germana e Dr. Caio Freitas',
        'mapa_b': 'Como chegar', 'zap_msg': 'Olá! Vim pelo Instagram e gostaria de agendar uma avaliação na Caeli.',
        'idioma': 'English', 'direitos': 'Caeli',
    },
    'en': {
        'titulo': 'Caeli · Links', 'desc': 'All Caeli links: book on WhatsApp, consultation form, treatments, results and directions.',
        'bio': 'Dentistry and facial harmonization<br>Perdizes, São Paulo, Brazil',
        'redes': 'Contact', 'destaque': 'Featured', 'dest_b': 'Personal consultation', 'dest_em': 'Answer in a minute and chat on WhatsApp',
        'g_agendar': 'Book', 'zap_b': 'Book on WhatsApp', 'form_b': 'Consultation form', 'form_s': 'Tell us what you need and continue on WhatsApp',
        'ligar_b': 'Call the clinic',
        'g_trat': 'Treatments', 'g_clinica': 'About Caeli', 'site_b': 'Caeli website', 'site_s': 'Get to know the clinic',
        'res_b': 'Results', 'res_s': 'Real before and after cases', 'prof_b': 'Team', 'prof_s': 'Dr. Eliete Germana and Dr. Caio Freitas',
        'mapa_b': 'Directions', 'zap_msg': 'Hello! I found you on Instagram and would like to book a consultation at Caeli.',
        'idioma': 'Português', 'direitos': 'Caeli',
    },
}


def pagina_links(lg):
    t, z, k = T[lg], Z[lg], LK[lg]
    a = '../' if lg == 'pt' else '../../'   # raiz dos assets
    site = '../'                            # a home no mesmo idioma
    outra = '../en/links/' if lg == 'pt' else '../../links/'
    url = f'{DOMINIO}/' + ('links/' if lg == 'pt' else 'en/links/')
    zap_ig = zap(k['zap_msg'])
    grupos = [
        (k['g_agendar'], [
            ('zap', k['zap_b'], TEL, zap_ig, True, 'zap'),
            ('form', k['form_b'], k['form_s'], f'{site}#avaliacao', False, ''),
            ('tel', k['ligar_b'], TEL, 'tel:+5511921137835', False, ''),
        ]),
        (k['g_clinica'], [
            ('globo', k['site_b'], k['site_s'], site, False, ''),
            ('fotos', k['res_b'], k['res_s'], f'{site}#resultados', False, ''),
            ('pessoas', k['prof_b'], k['prof_s'], f'{site}#profissionais', False, ''),
            ('pino', k['mapa_b'], z['loc_end_v'], MAPS, True, ''),
        ]),
        (k['g_trat'], [
            ('dente', tr[lg]['titulo'], z['com_caio'] if QUEM.get(tr['id']) == 'caio' else z['com_eliete'], f'{site}#d-{tr["id"]}', False, '')
            for tr in TRATAMENTOS
        ]),
    ]

    def ico(nome):
        return ICO['zap'] if nome == 'zap' else LK_ICO[nome]

    def bloco(titulo, itens):
        linhas = ''.join(
            f'<li><a class="lk{" lk--" + m if m else ""}" href="{e(h)}"{" target=\"_blank\" rel=\"noopener\"" if fora else ""}>'
            f'<span class="lk__ic">{ico(ic)}</span><b class="lk__txt">{e(n)}</b>'
            f'<span class="lk__seta">{LK_ICO["seta"]}</span></a></li>'
            for ic, n, d, h, fora, m in itens)
        return f'<section class="lgrupo"><h2>{e(titulo)}<sup>{len(itens):02d}</sup></h2><ul class="lgrupo__lista">{linhas}</ul></section>'

    col1 = bloco(*grupos[0]) + bloco(*grupos[1])
    col2 = bloco(*grupos[2])
    robots = 'noindex, follow'
    outra_lang = 'en' if lg == 'pt' else 'pt-BR'
    return f'''<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(k['titulo'])}</title>
<meta name="description" content="{e(k['desc'])}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#ffffff">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Caeli">
<meta property="og:title" content="{e(k['titulo'])}">
<meta property="og:description" content="{e(k['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMINIO}/assets/img/og.jpg">
<link rel="icon" href="{a}assets/img/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{a}assets/img/apple-touch-icon.png">
<link rel="preload" href="{a}assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{a}{versao("assets/css/links.css")}">
<script>try{{if(localStorage.getItem('caeli-zelo-tema')==='escuro')document.documentElement.dataset.tema='escuro'}}catch(_){{}}</script>
</head>
<body class="pg-links">
<main class="lks">
  <header class="lks__perfil">
    <a class="lks__logo" href="{site}" aria-label="Caeli">{LOGO_V}</a>
    <h1 class="lks__nome">Caeli</h1>
    <p class="lks__bio">{k['bio']}</p>
    <nav class="lks__redes" aria-label="{e(k['redes'])}">
      <a href="{zap_ig}" target="_blank" rel="noopener" aria-label="WhatsApp">{ICO['zap']}</a>
      <a href="tel:+5511921137835" aria-label="{e(k['ligar_b'])}">{LK_ICO['tel']}</a>
      <a href="{MAPS}" target="_blank" rel="noopener" aria-label="{e(k['mapa_b'])}">{LK_ICO['pino']}</a>
      <a href="{outra}" hreflang="{outra_lang}" lang="{outra_lang}" aria-label="{e(k['idioma'])}" class="lks__idioma">{t['outra_rot']}</a>
    </nav>
    <a class="lks__destaque" href="{site}#avaliacao">
      <img src="{a}assets/img/dra-rosto-160.webp" width="160" height="160" alt="" decoding="async">
      <span><b>{e(k['dest_b'])}</b><em>{e(k['dest_em'])}</em></span>
      <span class="lk__seta">{LK_ICO['seta']}</span>
    </a>
  </header>
  <div class="lks__colunas">
    <div class="lks__col">{col1}</div>
    <div class="lks__col">{col2}</div>
  </div>
</main>
<footer class="lks__pe">
  <p>© 2026 Caeli · {t['rod_resp']}</p>
  <span class="credito">{t['credito']} <a href="https://grbrands.com.br" target="_blank" rel="noopener">{GR_ICO}<b>GR Brands</b><i>.</i></a></span>
</footer>
</body>
</html>
'''


def main():
    (RAIZ / 'links').mkdir(exist_ok=True)
    (RAIZ / 'links' / 'index.html').write_text(pagina_links('pt'), encoding='utf-8')
    (RAIZ / 'en' / 'links').mkdir(parents=True, exist_ok=True)
    (RAIZ / 'en' / 'links' / 'index.html').write_text(pagina_links('en'), encoding='utf-8')
    (RAIZ / 'index.html').write_text(pagina('pt'), encoding='utf-8')
    (RAIZ / 'en').mkdir(exist_ok=True)
    (RAIZ / 'en' / 'index.html').write_text(pagina('en'), encoding='utf-8')
    robots = 'User-agent: *\nDisallow: /\n' if PREVIA else f'User-agent: *\nAllow: /\nSitemap: {DOMINIO}/sitemap.xml\n'
    (RAIZ / 'robots.txt').write_text(robots, encoding='utf-8')
    (RAIZ / 'sitemap.xml').write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + ''.join(f'  <url><loc>{DOMINIO}/{p}</loc><xhtml:link rel="alternate" hreflang="pt-BR" href="{DOMINIO}/"/><xhtml:link rel="alternate" hreflang="en" href="{DOMINIO}/en/"/></url>\n' for p in ('', 'en/'))
        + '</urlset>\n', encoding='utf-8')
    print('ok', 'prévia' if PREVIA else 'final')


main()
