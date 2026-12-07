#!/usr/bin/env python3
"""Caeli Zelo · gera index.html (PT) e en/index.html (EN). Versão no molde do site da Zelo, nas cores do site atual.

Rode:  python3 _fonte/build.py            (site final, indexável; preencha DOMINIO)
       python3 _fonte/build.py --previa   (prévia do GitHub Pages, com noindex)
Textos compartilhados em _fonte/dados.py; os desta versão estão em Z, abaixo. CSS e JS em assets/.
"""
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

# fotos de resultado por área: (id, legenda pt, legenda en, orientação do antes/depois)
AREAS = [
    ('harmonizacao', {'pt': 'Harmonização', 'en': 'Harmonization'}),
    ('estetica', {'pt': 'Estética', 'en': 'Cosmetic'}),
    ('restauracoes', {'pt': 'Restaurações', 'en': 'Restorations'}),
    ('implantes', {'pt': 'Implantes', 'en': 'Implants'}),
]
RESULTADOS = [
    ('5a0be2', 'harmonizacao', 'Lipo de papada', 'Double chin reduction', 'h'),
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
    ('dra-retrato.webp', .6667, '50% 18%'), ('res/r-7cfa64.webp', .68, '50% 30%'), ('fachada.webp', .8, '50% 50%'),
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
    },
}

def _logo(nome):
    svg = (pathlib.Path(__file__).resolve().parent / nome).read_text(encoding='utf-8')
    return svg.replace('fill="var(--ouro, #D1A541)"', 'class="ouro" fill="#D1A541"').replace('role="img" aria-label="Caeli"', 'aria-hidden="true" focusable="false"').replace('role="img" aria-label="Caeli Odontologia e Estética"', 'aria-hidden="true" focusable="false"')


LOGO_H = _logo('logo-inline-horizontal.svg')
LOGO_V = _logo('logo-inline-vertical.svg')

SETA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'


def e(s):
    return html.escape(s, quote=True)


def zap(txt):
    return f'https://wa.me/{ZAP}?text=' + urllib.parse.quote(txt)


def foto(fid, ori, leg, t, r, grupo, extra=''):
    tags = (f'<span class="tag tag--a tag--{ori}">{t["antes"]}</span><span class="tag tag--d tag--{ori}">{t["depois"]}</span>') if ori else ''
    return (f'<button type="button" class="foto" data-lb="{grupo}" data-src="{r}assets/img/res/r-{fid}.webp" data-ori="{ori}" data-leg="{e(leg)}" aria-label="{t["ampliar"]}: {e(leg)}"{extra}>'
            f'<img src="{r}assets/img/res/t-{fid}.webp" alt="{e(leg)}" loading="lazy" decoding="async">{tags}</button>')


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

    faixa = ''.join(f'<div class="mq__item" style="--r:{p}"><img src="{r}assets/img/{arq}" alt="" decoding="async" style="object-position:{pos}"></div>' for arq, p, pos in FAIXA)
    fatos = ''.join(f'<div><b data-conta="{n}" data-pre="{pre}" data-mil="{mil}">{pre}{int(n):,}'.replace(',', mil or ',') + f'</b>{txt}</div>' for n, pre, mil, txt in z['fatos'])
    passos = ''.join(f'<li class="reveal"><b><i>{k + 1:02d}</i>{e(a)}</b> <span>{e(b)}</span></li>' for k, (a, b) in enumerate(z['passos']))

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
            + f'<a class="btn btn--ink btn--cheio" href="{zap(z["zap_trat"].replace("{trat}", c["titulo"].lower() if lg == "pt" else c["titulo"]))}" target="_blank" rel="noopener">{ICO["zap"]}{t["cta"]}</a>'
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
    d1, p1 = prof('eliete', eliete_nome, 'CRO 160065', z['eliete_role'], 'dra-sentada.webp', 1000, 1500, [z['eliete_bio']], z['eliete_tags'], '50% 22%')
    d2, p2 = prof('caio', t['caio_nome'], 'CRO 153891', z['caio_role'], 'dr-caio.webp', 838, 1045, t['caio_txt'], z['caio_tags'], '50% 30%')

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
    tx = {k: t[k] for k in ('ant', 'prox', 'fechar')}
    tx.update({'menu_abrir': z['menu_abrir'], 'menu_fechar': z['menu_fechar'], 'inicio': z['inicio']})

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
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,300..700&display=swap">
<link rel="stylesheet" href="{r}assets/css/style.css">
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
  <div class="hero__fundo" aria-hidden="true"><img src="{r}assets/img/fachada.webp" alt="" width="523" height="650" fetchpriority="low"></div>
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
      <figure class="about__foto"><img src="{r}assets/img/atendimento.webp" alt="{e(t['alt_1'])}" width="492" height="715" loading="lazy"></figure>
    </div>
    <div class="card steps reveal">
      <h4>{z['como']}</h4>
      <ol class="services">{passos}</ol>
      <a class="btn btn--ink" href="{zap_geral}" target="_blank" rel="noopener">{z['comecar']}</a>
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
  <div class="dlg__pe"><span>{t['lb_dica']}</span><kbd>{t['esc']}</kbd></div>
</dialog>

<script>window.CAELI={json.dumps(tx, ensure_ascii=False)};</script>
<script src="{r}assets/js/main.js" defer></script>
</body>
</html>
'''


def main():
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
