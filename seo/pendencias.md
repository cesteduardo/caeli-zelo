# Pendências

- {{PREENCHER_DOMINIO}}: domínio final (o build sem `--previa` usa isso em canonical, OG, sitemap).
- Instagram da clínica: não há link no site atual e a busca não achou o perfil. Pedir o @ e pôr no rodapé.
- Confirmar se (11) 92113-7835 é WhatsApp (o site atual usa um link wa.me/message, que não aceita texto pronto).
- Logo da Caeli: não existe arquivo; o nome está escrito em Inter. Trocar pelo logo oficial quando houver.
- "10 minutos da Praça Sílvio de Almeida" veio do site atual; confirmar a referência.
- Horário de atendimento: não consta no site atual.
- Sugestões de copy (títulos novos): "Com experiência em clínicas renomadas...", passos do "Como funciona" montados a partir do "Por que escolher" do site atual.
- Planilha de leads do formulário de avaliação: criar a planilha + Apps Script (doPost) e pôr a URL em `PLANILHA` no `_fonte/build.py`. O formulário já manda `nome, whatsapp, tratamento, quando, horario, idioma, pagina, data` (POST form-urlencoded) e abre o WhatsApp sem esperar a resposta.
- Página de links (`/links/` e `/en/links/`, noindex) para a bio do Instagram: quando houver o @, pôr o link do Instagram no rodapé do site. Os tratamentos da página de links abrem direto a ficha (`/#d-implantes` etc.).
- Sugestões de copy (novas, para aprovar): seção "Avaliação" (títulos, perguntas e respostas do formulário), textos da página de links e a assinatura "Dra. Eliete Germana · Cirurgiã-dentista · CRO 160065" no cartão "Sobre".
