# ROTAV3 Systems — página de vendas (site estático)

Página de vendas do ROTAV3 em **www.rotav3.com.br**. Versão atual: 9 (27/12/2026). A versão 6 (24/10/2026) foi refeita a partir do
sistema real, para mostrar o que ele faz de verdade — importação das notas, mapa com todos os
pedidos, criação de rota, link do motorista, baixas em tempo real e assistente de IA.

É um site estático (HTML, CSS e JavaScript), sem etapa de build: os arquivos desta pasta são o site.

## O que tem na página

| Seção | O que mostra | Arquivo |
| --- | --- | --- |
| Topo | Título "Rotas prontas no automático. Cada entrega e coleta acompanhada no mapa.", "Ver o sistema por dentro" (pede e-mail e senha de demonstração pelo WhatsApp), "Agendar demonstração" e um filme em 5 cenas feito com as telas do sistema (importar notas → mapa → gerar rota → enviar ao motorista → acompanhar ao vivo). Fundo com a maquete 3D. | `js/filme.js` |
| Telas reais | Capturas do sistema funcionando (dados de exemplo), em abas: painel, pedidos, roteirização, rota enviada, motorista e painel no celular. Tocar amplia; no celular a tela de computador abre maior para arrastar. Imagens em `img/telas/`. | `js/main.js` |
| Um dia de operação | Linha do tempo das 07:00 às 17:30 com telas pequenas do sistema; a linha dourada enche com a rolagem. | `js/dia.js` |
| Criar rota | Planejador interativo no mapa de ruas (OpenFreeMap): veículo, entregas/coletas/as duas, saída, capacidade e limite de paradas; "Montar a próxima viagem" com os pedidos que sobraram. Gera a primeira rota sozinho quando aparece. | `js/planejador.js`, `js/roteiro.js` |
| Mapa 3D | Maquete da Grande São Paulo com os limites reais dos municípios (IBGE), relevo pela quantidade de pedidos, 86 pinos com filtro (todos, entregas, coletas, com horário) e lista por cidade. | `js/mapa3d.js`, `js/dados-regiao.js` |
| Ao vivo | A **tela do motorista real do sistema** (modo demonstração) dentro de um celular. Cada baixa marcada nele atualiza o painel do escritório ao lado (progresso, mapa, motivo, foto). | `js/aovivo.js` |
| Acompanhamento | A posição do veículo pelo celular do motorista, com a permissão dele, só durante a rota (capturas reais do painel e do celular). A página não oferece equipamento nem instalação. | `index.html` |
| IA | Conversa de exemplo com as três perguntas do sistema; respostas calculadas com os 86 pedidos fictícios do mapa. | `js/ia.js` |
| Quem faz | Foto do Henrique, história em três parágrafos e o WhatsApp. | `index.html`, `img/henrique-fundador.webp` |
| Funções, Como começar, Preço, Perguntas, Contato | Texto e formulários (abrem o WhatsApp com a mensagem pronta). Preço: R$ 34,90 por veículo por mês, com exemplos de 3, 5 e 10 veículos. Teste de 15 dias só no bloco de preço e nas perguntas. | `index.html`, `js/main.js` |

Todos os dados das demonstrações são **fictícios** e a página avisa isso em cada lugar. Nada do que
o visitante faz nas demonstrações sai do navegador dele.

## Ver no seu computador

Os scripts usam módulos JavaScript, que não carregam abrindo o `index.html` com duplo clique. Use um
servidor local:

- **Python:** dentro desta pasta, `python -m http.server 8080` e abra `http://localhost:8080`.
- **VS Code:** extensão "Live Server" → botão direito no `index.html` → "Open with Live Server".

A seção "Ao vivo" carrega a tela do motorista publicada no endereço do sistema
(`motoristaDemoUrl` em `js/config.js`) e aceita mensagens dela também em `localhost`.

## Publicar (repositório `P-ginadevendasv3`, GitHub Pages)

O site é publicado pelo GitHub Pages a partir da branch `main`, pasta raiz, com o domínio no arquivo
`CNAME`. Para atualizar: envie os arquivos desta pasta para o repositório (pelo `git push` ou em
**Add file → Upload files**) e aguarde 1 a 2 minutos.

O repositório é público. Nunca coloque senhas ou tokens nestes arquivos.

## Onde alterar cada coisa

- **WhatsApp, envio dos formulários, endereço do motorista de exemplo, mapa de ruas:** `js/config.js`.
  - `whatsappNumber`: `5511918506103`.
  - `formEndpoint`: vazio = os formulários abrem o WhatsApp com a mensagem pronta. Preenchido (webhook
    do n8n, Formspree, Make, Apps Script), os formulários pedem também e-mail e WhatsApp e enviam um
    POST comum (`application/x-www-form-urlencoded`) com `tipo` (`acesso` ou `agendar`), `nome`,
    `empresa`, `frota`, `email`, `telefone`, `interesse`, `origem` e `enviadoEm`. O destino precisa
    responder 2xx e liberar o domínio do site em CORS.
- **Mensagens do WhatsApp:** função `mensagem()` em `js/main.js`.
  - Ver o sistema: "Olá! Quero ver o sistema ROTAV3 por dentro. Pode me enviar um acesso de
    demonstração (e-mail e senha)? Sou …, da …. E-mail para o acesso: …"
  - Agendar: "Olá! Sou …, da …. Temos … veículos. Gostaria de agendar uma demonstração do ROTAV3 com
    os dados da nossa operação."
  - Consultar valor: "Olá! Sou …, da …. Temos … veículos. Gostaria de saber o valor do ROTAV3 para a
    nossa frota."
- **Textos, preço inicial e perguntas:** `index.html` (o "a partir de" também está no `<meta name="description">` e no JSON-LD).
- **Pedidos do planejador, rota do topo, veículos:** `js/dados.js`.
- **Cores, tamanhos e espaçamentos:** variáveis no começo de `css/style.css`.
- **CNPJ:** rodapé do `index.html`, dados estruturados (JSON-LD) e `privacidade.html`.

## Como responder um pedido de "Ver o sistema"

1. A mensagem chega no WhatsApp com nome, empresa e e-mail.
2. No sistema, entre como administrador → **Acessos** → "Criar acesso de demonstração" com o nome e o
   e-mail. O sistema gera a senha e o botão do WhatsApp manda link, e-mail, senha e validade (7 dias).
3. A conta de demonstração entra com 86 pedidos fictícios, não vê nem altera os dados reais e pode
   gerar rotas, abrir a tela do motorista e conversar com a IA (com limite por hora no servidor).

As regras do banco (`firebase/database.rules.json` no repositório do sistema) precisam estar
publicadas no Firebase para a página Acessos gravar.

## Mapas e 3D

- **Mapa 3D:** imagem pré-renderizada (three.js r169) com os limites dos municípios do IBGE e rodovias
  e rios do Natural Earth; os pinos, rótulos e o CD são HTML por cima da imagem, nas posições
  calculadas na renderização. Nada de WebGL no celular do visitante. Como refazer:
  `ferramentas/mapa-3d/README.md`.
- **Fundo dos mapas do filme e do painel ao vivo:** `img/mapa-guarulhos.svg`, ilustrativo (limites
  reais, quadras só como textura).
- **Planejador:** mapa de ruas do OpenFreeMap (gratuito, sem chave, uso comercial permitido), com o
  OpenStreetMap como reserva se o mapa vetorial não carregar.
- **Rota do planejador:** calculada no navegador (`js/roteiro.js`) com as mesmas regras do sistema
  (capacidade, limite de paradas, janela de horário, entregas antes das coletas, 15 min por parada,
  jornada de 8 h), mas com distância em linha reta × 1,3. A página diz isso logo abaixo do mapa.

## Animações e acessibilidade

- O filme do topo avança sozinho só quando está na tela, tem botão de pausa e capítulos clicáveis.
- Com "reduzir movimento" ligado no aparelho, nada anda sozinho: cada cena aparece pronta.
- A linha do "dia de operação" e o endireitar do filme usam animação ligada à rolagem
  (`animation-timeline`) só nos navegadores que suportam; nos outros, ficam no estado final.
- Formulários com rótulos, mensagens de erro ligadas aos campos e foco visível.

## Fontes e licenças

- Fontes servidas pelo próprio site (`fonts/`, recorte latino em WOFF2): Inter, Sora e JetBrains
  Mono, licença SIL Open Font License (arquivos `OFL-*.txt`).
- Ícones 3D: Fluent Emoji (Microsoft, licença MIT — `img/ic/LICENSE-fluent-emoji.txt`).
- Leaflet (BSD-2), MapLibre GL JS (BSD-3) e o plugin maplibre-gl-leaflet (ISC) em `vendor/`.
- Mapas: © colaboradores do OpenStreetMap, OpenMapTiles, OpenFreeMap. Limites: IBGE. Natural Earth:
  domínio público. Os créditos aparecem no rodapé e nos mapas.

## O que foi testado (24/10/2026)

Chromium (Playwright) a 1440, 390, 360 e 320 px de largura e com "reduzir movimento": filme e
capítulos, pausa, planejador (gerar, trocar veículo e tipo, próxima viagem, fora da janela,
recomeçar), filtros e dicas do mapa 3D, tela do motorista real dentro do celular mandando as baixas
para o painel (sem rolar a página de fora), conversa da IA, modelos ampliando, os dois formulários
(validação e mensagem do WhatsApp), menu do celular, sem rolagem lateral e sem erros no console.

Não foi possível testar daqui: os mapas de ruas reais (o ambiente de teste bloqueia os servidores de
mapa) e o Safari do iPhone.

## Domínio www.rotav3.com.br (comprado em 23/10/2026, válido até 23/10/2027)

- Registrado no Registro.br no CNPJ da ROTAV3; DNS do próprio Registro.br.
- 4 registros A no domínio sem www (185.199.108.153, .109.153, .110.153, .111.153) e CNAME `www` →
  `hesantss-pixel.github.io`.
- `CNAME`, endereço canônico, `robots.txt` e `sitemap.xml` apontam para o domínio.
- Em Settings → Pages, marque **Enforce HTTPS** quando a opção estiver disponível.

## Histórico

- v1 a v5.8 (18 a 23/10/2026): primeira página, versões com painel em perspectiva, maquetes 3D
  ilustrativas, planejador, mapas de pedidos, oferta e preços, domínio próprio.
- **v6 (24/10/2026):** página refeita a partir do sistema real; "Ver o sistema" no topo; filme do
  produto; dia de operação; planejador com as regras do sistema; mapa 3D da Grande SP; tela do
  motorista real sincronizando com o painel; IA; modelos com a identidade de outras empresas; fontes no próprio site.
- **v6.1 (25/10/2026):** título "Rotas prontas no automático. Cada entrega e coleta acompanhada no
  mapa."; tabela de planos trocada por "a partir de R$ 197/mês" + consulta do valor pela frota.
- **v6.2 (01/11/2026):** seção "Telas reais" com capturas do sistema atual; seção "Rastreamento"
  (celular do motorista incluso + rastreador no veículo sob consulta); preço tirado da página (só
  consulta); demonstração com as notas do próprio cliente; e-mail rotav3systemy@gmail.com.

## Versão 8 (04/12/2026): oferta aberta e telas gravadas do sistema

Mudanças feitas a partir da pesquisa de 04/12 sobre por que as transportadoras somem depois de ver o
sistema. O Henrique escolheu:
- **Preço:** "a partir de R$ 197 por mês" no site, no lugar de "sob consulta". O valor exato
  depende da frota e é passado na primeira conversa.
- **Oferta Cliente Fundador:** 3 vagas e piloto de 30 dias sem taxa de adesão. O resultado é
  combinado por escrito antes de começar: se não vier, o cliente não paga; se vier, a mensalidade
  fica congelada por 12 meses.
- **Compromissos publicados:**
  - sem fidelidade;
  - aviso de 90 dias e entrega dos dados se a ROTAV3 encerrar o serviço;
  - atendimento pelo WhatsApp de segunda a sexta, em horário comercial.
  - A entrega dos dados no cancelamento **não** foi prometida.

O que mudou na página:
- **Topo:** o botão principal virou "Ver com as notas da minha empresa", e a nota de baixo traz o
  preço. O texto diz que o ROTAV3 funciona junto com o TMS.
- **Como começar:** o caminho principal é mandar as notas de um dia. O acesso de demonstração de 7
  dias ficou como segunda opção. O bloco "Junto com o TMS que você já usa" explica a troca por
  arquivo (XML, planilha, PDF, 081 do SSW e a planilha de baixas com códigos do SSW), sem prometer
  integração automática.
- **Preços:** cartão com "a partir de R$ 197", Cliente Fundador e Nossos compromissos.
  - O botão "Quero uma vaga de fundador" abre a janela com `interesse=fundador`, e a mensagem do
    WhatsApp cita a vaga.
- **Perguntas:** respostas novas para preço, teste e "Preciso trocar o sistema que já uso?", mais
  a pergunta nova "Quem está por trás do ROTAV3?".
- **WhatsApp novo:** (11) 91850-6103, trocado no `js/config.js`, no `index.html`, na
  `privacidade.html` e nos `termos.html`.
- **Dados estruturados:** `offers` com `lowPrice` 197 BRL.

**Telas gravadas.** As imagens do topo (`filme-1`, `2`, `3` e `5`) e das abas Painel, Pedidos,
Mapa, Roteirização, Cubagem (aba nova) e Rota ao vivo, mais a faixa do rastreamento, saem do
vídeo que o Henrique gravou do sistema (`RotaV3_video_completo.mp4`, 2560×1196). São da conta de
demonstração, com o mapa de ruas real.
- **Cuidados de privacidade:**
  - o e-mail, o avatar e o "Sair" do cabeçalho foram cobertos;
  - o nome do CD da conta de demonstração foi tirado da legenda do mapa;
  - a seta do mouse foi apagada copiando a mesma área de outro quadro da mesma tela.
- **O que continua igual:** as imagens de celular (motorista, painel no celular, mapa no celular),
  a frota e "Sua marca" seguem sendo capturas com o Firebase simulado.
- **Formato do topo:** passou a ser 1600×916 (`aspect-ratio` no CSS); o `filme-4` foi
  reenquadrado sem cortar os celulares.
- **Nitidez:** os quadros de vídeo recebem um leve realce de nitidez.

## Versão 9 (27/12/2026): só o sistema, preço por veículo e 15 dias de teste

Decisões do Henrique em 25 e 27/12:
- **Só o sistema.** Saiu toda a oferta de equipamento. O acompanhamento é pelo celular do motorista.
- **Preço:** R$ 34,90 por veículo por mês, sem fidelidade e sem valor mínimo mensal.
- **Teste:** 15 dias sem pagar, para 3 Clientes Fundadores. A cobrança começa depois, se o resultado
  definido com o cliente aparecer e ele quiser continuar. O preço fica congelado por 12 meses.

O que mais mudou:
- Um botão principal ("Ver com as notas da minha empresa") e um secundário ("Pedir acesso de demonstração").
- Para quem é (a partir de três veículos), a dor da rota na planilha e a seção "Quem faz".
- Saiu a promessa de painel com a marca do cliente: o sistema não tem essa função.
- A jornada passou de 8 h para 10 h (8 h + 2 h extras), igual ao sistema desde 02/12, no texto e no simulador.
- A opção 081 do SSW e o PDF de ordem de coleta saíram das promessas: o 081 não foi testado com arquivo
  real, e a ordem de coleta só é lida num modelo. A página diz que conferimos o arquivo com o cliente.

Testes: `t_hero` e `t_oferta`, no repositório do sistema (`tests/tela`), com `PAGINA_VENDAS`.

## Telas nítidas (27/12/2026)

As telas da v8 tinham saído da primeira metade do vídeo, que está comprimida demais. Agora:
- **Pedidos, Frota e celular do motorista:** capturas do sistema rodando, em resolução dobrada, com o
  Firebase simulado e os 234 pedidos de teste.
- **Painel, Roteirização, Rotas da frota, Rota ao vivo e Cubagem:** quadros da segunda metade do vídeo
  (depois de 2 min 45 s), que é nítida em 2560 px, com o mapa do Google. O e-mail do cabeçalho foi trocado
  pelo de exemplo e a seta do mouse foi removida.
- **Mapa geral:** menu, filtros e legenda capturados do sistema; o mapa ainda é o do vídeo, da parte menos
  nítida. Trocar por uma captura de tela da página Mapa.

Os scripts estão em `ferramentas/telas-sistema/v9/`.

## Telas reais do sistema (v7, 21/11/2026)

As imagens de `img/telas/` são capturas do sistema ROTAV3 de verdade rodando, com dados de
exemplo (transportadora, clientes, motoristas e placas fictícios). Para gerar de novo:

```bash
cd /caminho/do/2slrotav3 && python3 -m http.server 8771 &
cd ferramentas/telas-sistema
node capturar.js            # gera os PNG em saida/ (Firebase simulado, sem internet)
python3 montar_imagens.py   # converte em WebP e monta os quadros do topo em img/telas/
```

- O fundo do mapa é um desenho nosso (`mapa-fundo-claro.svg`), porque o ambiente de captura não
  acessa os blocos do mapa de ruas. A página avisa isso abaixo das telas.
