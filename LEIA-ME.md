# Caeli Zelo · proposta de site (versão no molde da Zelo)

Mesmo conteúdo da versão "Caeli" (pasta ../Caeli), com o sistema do site da Zelo Odontologia
e as cores do site atual da clínica: cacau #4D3F32, dourado #D1A541, nude #F4EFE8. Inter. PT e EN, modo claro e escuro.

- Textos compartilhados em `_fonte/dados.py`; os desta versão no dicionário `Z` de `_fonte/build.py`.
- `python3 _fonte/build.py --previa` gera a prévia do GitHub Pages (noindex); sem `--previa`, o site final (preencha `DOMINIO`).
- CSS em `assets/css/style.css`, JS em `assets/js/main.js` (editados direto).
- Fotos: as do site atual (draelietegermana.com.br); originais em ../Caeli/_fonte/originais.
- Agendamento pelos botões do WhatsApp (11) 92113-7835, com mensagem pronta por tratamento e por profissional.
- Formulário qualificador na seção "Avaliação" (depois de Profissionais): nome, WhatsApp, interesse, quando começar e melhor horário; valida ao digitar e ao colar (padrão GR 2), manda o lead para a planilha (`PLANILHA` no build.py, vazio por enquanto) e abre o WhatsApp com a mensagem pronta.
- Página de links para o Instagram: `/links/` e `/en/links/`, gerada pelo mesmo build (`pagina_links`), CSS em `assets/css/links.css`.
- Inter servida pelo próprio site (`assets/fonts`, variável 300–700), sem Google Fonts.
- Foto do atendimento: `atendimento-quadro.webp` é o retângulo de dentro do arco original (488 px, largura nativa; não ampliar). Fachada nova (08/12) em `fachada.webp` (faixa) e `fachada-fundo.webp` (fundo do topo); original em ../Caeli/_fonte/originais/fachada-nova-2026-12-08.png.
- Fotos de resultado: `res/r-<id>.webp` (grande, até ~1200 px) e `res/t-<id>.webp` (miniatura, lado menor 560 px); cadastro em `RESULTADOS` (build.py) e nas `fotos` de cada tratamento (dados.py). Orientação: `h` lado a lado, `ht` lado a lado com etiquetas no alto (quando a assinatura da foto fica embaixo), `v` em cima e embaixo, vazio = foto única. As medidas são lidas com Pillow (ou `magick`, se não houver Pillow).
- Faixa do topo: o build gera cópias leves em `assets/img/faixa/` (640 px de altura) a partir das fotos listadas em `FAIXA`.
- Miniaturas: o build cria `res/m-<id>.webp` (360 px) a partir das `t-` e o navegador escolhe pelo tamanho da tela. CSS e JS levam `?v=` com o resumo do conteúdo: depois de editar um deles, rode o build.
