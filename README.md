# Claude Skills em Português 🇵🇹

Coleção de **40 skills para o Claude**, escritas em português de Portugal, para desenvolvimento de jogos, software, produto e negócio.

Uma *skill* é uma pasta com um ficheiro `SKILL.md`: instruções que o Claude carrega quando a tarefa encaixa na descrição. Ensinam-lhe um método de trabalho (como depurar, como rever segurança, como publicar um jogo na Steam) em vez de respostas genéricas.

## Porquê estas skills

- **Em português**, com termos e contexto europeus (RGPD, `pt-PT`, IVA).
- **Práticas e verificáveis:** cada skill diz o que fazer, como confirmar que ficou bem e o que entregar no fim.
- **Seguras por defeito:** gastos, publicações, credenciais e ações irreversíveis ficam sempre sujeitos a aprovação do utilizador.
- **Honestas sobre limites:** dizem o que não é possível fazer no ambiente (sem emulador, sem GPU, sem ouvir som) em vez de fingir.
- **Ligadas entre si:** skills como `factory-orchestration` e `projeto-ponta-a-ponta` coordenam as outras.

## Skills

As skills estão organizadas por área em `skills/<área>/<skill>/`.

### [🎮 Jogos](skills/jogos) — 12 skills

Criar, polir, testar e publicar jogos (Unity, web, Roblox, Steam).

| Skill | Para que serve |
| --- | --- |
| [`especialista-jogos`](skills/jogos/especialista-jogos/SKILL.md) | Qualquer pedido de criação de jogos (Unity, Godot, Unreal, Roblox, Phaser, three.js, PixiJS, Bevy, pygame, LÖVE, Defold, Ebitengine): mecânicas, física, IA, UI, save, assets, publicar. |
| [`unity6-gamedev`](skills/jogos/unity6-gamedev/SKILL.md) | Escrever, corrigir ou rever código e projetos Unity 6 (C#): MonoBehaviours, física, Input System, Animator, NavMesh, ScriptableObjects, Tilemap, builds e tamanho de build. |
| [`unity-editor-automacao`](skills/jogos/unity-editor-automacao/SKILL.md) | Criar ferramentas e automações do Editor Unity 6: menus, janelas, inspectors, processamento automático de assets, operações em lote em cenas e prefabs, validações, testes e builds em linha de comando e CI. |
| [`jogos-web`](skills/jogos/jogos-web/SKILL.md) | Criar ou corrigir jogos no browser com Phaser, PixiJS ou three.js: estrutura de cenas, física arcade, carregamento de assets e glTF, materiais e luz, game loop, game feel e testes headless. |
| [`game-design-economia`](skills/jogos/game-design-economia/SKILL.md) | Desenhar e equilibrar um jogo: ciclo principal, progressão, curvas de dificuldade e XP, economia (fontes e sumidouros de moeda), recompensas, retenção, e simulações e playtests para validar os números. |
| [`game-feel-polimento`](skills/jogos/game-feel-polimento/SKILL.md) | Uma mecânica de jogo funciona mas parece fraca: screen shake, hit-stop, easing, squash and stretch, partículas, som, flashes e números, com níveis de intensidade e opções de acessibilidade (Unity, Roblox, web). |
| [`game-visual-qa`](skills/jogos/game-visual-qa/SKILL.md) | Inspecionar e corrigir a qualidade visual, espacial e artística de jogos (Unity, web, Roblox): objetos a flutuar ou enterrados, interseções, escalas, veículos e estradas, colliders e pivots, materiais, luz, câmaras, HUD e densidade, com capturas antes/depois. |
| [`prototipo-rapido`](skills/jogos/prototipo-rapido/SKILL.md) | Testar depressa se uma mecânica ou ideia de jogo vale a pena: brief com uma pergunta, protótipo descartável em greybox, HUD de debug, playtest e decisão manter, matar ou afinar, mais um GDD curto se for para continuar. |
| [`mundos-procedurais-abertos`](skills/jogos/mundos-procedurais-abertos/SKILL.md) | Gerar mapas, níveis e mundos procedurais ou abertos (terreno, biomas, cidades, masmorras, pontos de interesse) e fazê-los correr bem: seeds determinísticas, chunks, streaming, LOD e grandes distâncias em Unity, Roblox e web. |
| [`blender-assets-3d`](skills/jogos/blender-assets-3d/SKILL.md) | Criar ou preparar modelos e assets 3D com Blender por código (bpy): modelos low-poly e modulares, materiais PBR, UVs, LODs, colisões, animação simples, renders de pré-visualização e exportação glTF/FBX para Unity, Roblox e web. |
| [`audio-sound-design`](skills/jogos/audio-sound-design/SKILL.md) | Criar, tratar e integrar som em jogos, apps e vídeos: efeitos sonoros procedurais, processamento com ffmpeg (loudness, cortes, loops, formatos), variação, mixagem por buses, música adaptativa e licenças de áudio. |
| [`publicar-jogo-steam-itch`](skills/jogos/publicar-jogo-steam-itch/SKILL.md) | Publicar ou atualizar um jogo na Steam (Steamworks, SteamPipe, depots, branches beta, revisão) ou no itch.io (butler, canais, HTML5), incluindo checklists antes do lançamento. |

### [🛠️ Desenvolvimento de software](skills/desenvolvimento) — 14 skills

Construir, rever, testar e pôr em produção apps, sites, APIs e automações.

| Skill | Para que serve |
| --- | --- |
| [`projeto-ponta-a-ponta`](skills/desenvolvimento/projeto-ponta-a-ponta/SKILL.md) | Construir uma app, jogo, site ou funcionalidade de ponta a ponta: entender o pedido, desenhar, planear em tarefas, implementar com testes e verificar antes de entregar. |
| [`arquitetura-software`](skills/desenvolvimento/arquitetura-software/SKILL.md) | Decidir ou rever a arquitetura de uma app, jogo ou sistema antes de construir: componentes, fluxos de dados, fronteiras, escolha de tecnologias, casos limite, falhas, decisões registadas (ADR) e diagramas. |
| [`debugging-sistematico`](skills/desenvolvimento/debugging-sistematico/SKILL.md) | Qualquer bug, teste a falhar, erro de build, crash ou comportamento inesperado, antes de propor qualquer correção. |
| [`revisao-codigo-seguranca`](skills/desenvolvimento/revisao-codigo-seguranca/SKILL.md) | Rever código, um diff ou um projeto antes de publicar: bugs, segurança (OWASP), dados, concorrência, testes em falta e desempenho, corrigindo o óbvio e perguntando o ambíguo. |
| [`git-gestao-projetos`](skills/desenvolvimento/git-gestao-projetos/SKILL.md) | Organizar o trabalho de código e de projeto: Git (branches, commits, merges, conflitos, tags e versões), GitHub (issues, PRs, Actions, releases), changelog, e planeamento em tarefas, marcos e checkpoints. |
| [`backend-bases-dados`](skills/desenvolvimento/backend-bases-dados/SKILL.md) | Desenhar e construir backends e bases de dados de apps, jogos e sites: esquema e migrações Postgres/SQLite, índices, RLS, APIs REST, autenticação, filas, webhooks, Supabase e testes de backend. |
| [`deploy-infraestrutura`](skills/desenvolvimento/deploy-infraestrutura/SKILL.md) | Pôr apps, sites, APIs, bots ou servidores de jogo em produção e mantê-los: escolher alojamento, Docker, CI/CD, variáveis e segredos, bases de dados, domínios, HTTPS, monitorização, backups e rollback. |
| [`desempenho-e-custos`](skills/desenvolvimento/desempenho-e-custos/SKILL.md) | Medir e otimizar velocidade (Core Web Vitals, backend, bundles, FPS em jogos) e reduzir custos de servidores, cloud e APIs de IA, com medições antes e depois. |
| [`apps-mobile-expo`](skills/desenvolvimento/apps-mobile-expo/SKILL.md) | Criar, melhorar ou publicar apps Android e iOS com Expo/React Native (ou preparar apps nativas para as lojas): estrutura, Expo Router, UI nativa, dados offline, notificações, desempenho, testes, EAS Build/Submit/Update. |
| [`qa-webapp-playwright`](skills/desenvolvimento/qa-webapp-playwright/SKILL.md) | Testar uma app ou site web no browser com Playwright: percorrer fluxos, tirar screenshots, apanhar erros de consola e de rede, corrigir os bugs e voltar a testar. |
| [`ia-em-produtos`](skills/desenvolvimento/ia-em-produtos/SKILL.md) | Integrar IA (LLMs) numa app, site, jogo ou automação: escolher modelo, prompts, saídas estruturadas, ferramentas, RAG, agentes, avaliações, segurança contra prompt injection, custos, latência e privacidade. |
| [`automacao-workflows`](skills/desenvolvimento/automacao-workflows/SKILL.md) | Automatizar processos com n8n (ou Make/Zapier), APIs e webhooks: desenhar workflows, receber e enviar webhooks com segurança, tratar erros e retries, credenciais, testes e publicação controlada. |
| [`reference-to-implementation`](skills/desenvolvimento/reference-to-implementation/SKILL.md) | O utilizador dá uma referência externa (vídeo do YouTube ou de gameplay, jogo, app, site, repositório GitHub, tutorial, método de negócio, automação, screenshot, documentação) e quer essas funcionalidades implementadas e testadas num projeto dele. |
| [`factory-orchestration`](skills/desenvolvimento/factory-orchestration/SKILL.md) | Coordena qualquer tarefa com vários passos (código, jogos, apps, sites, negócio, marketing), da oportunidade ao lançamento: escolhe as skills certas sem duplicar, gere contexto e tokens, e só pede aprovação para gastos, pagamentos, publicações, credenciais e ações irreversíveis. |

### [🎨 Design, qualidade e conformidade](skills/design-e-qualidade) — 5 skills

Rever o aspeto, a acessibilidade, as línguas, a privacidade e as métricas de um produto.

| Skill | Para que serve |
| --- | --- |
| [`revisao-design-visual`](skills/design-e-qualidade/revisao-design-visual/SKILL.md) | Auditar o design de um site, app ou jogo já feito (ou de um mockup): hierarquia, tipografia, cor, espaçamento, estados, responsivo, movimento e aspeto genérico de IA, com correções concretas. |
| [`acessibilidade`](skills/design-e-qualidade/acessibilidade/SKILL.md) | Auditar e corrigir a acessibilidade de sites, apps e jogos: WCAG 2.2 AA com axe-core e Playwright, teclado, leitores de ecrã, contraste, movimento, formulários, apps móveis e opções de acessibilidade em jogos. |
| [`localizacao-i18n`](skills/design-e-qualidade/localizacao-i18n/SKILL.md) | Preparar apps, sites e jogos para várias línguas e mercados: extrair textos, chaves e ficheiros de tradução, plurais e formatos (ICU, Intl), datas e moedas, RTL, pseudo-localização, glossário, tradução com revisão, Unity Localization e Roblox. |
| [`privacidade-rgpd`](skills/design-e-qualidade/privacidade-rgpd/SKILL.md) | Desenhar ou rever apps, sites, jogos ou automações que tratam dados pessoais na UE: RGPD, minimização, consentimento e cookies, direitos dos utilizadores, retenção, segurança, subcontratantes, política de privacidade e menores. |
| [`analytics-metricas`](skills/design-e-qualidade/analytics-metricas/SKILL.md) | Definir o que medir num produto, site, app ou jogo e montar a medição: métricas e KPIs, plano de eventos, instrumentação respeitando o RGPD, funis, coortes e retenção, telemetria de jogos, dashboards e validação dos dados. |

### [📈 Negócio e marketing](skills/negocio-e-marketing) — 8 skills

Encontrar ideias, validar, definir preços, escrever textos, lançar e gerir um negócio digital.

| Skill | Para que serve |
| --- | --- |
| [`business-factory`](skills/negocio-e-marketing/business-factory/SKILL.md) | Encontrar oportunidades legítimas de receita digital e levá-las até um produto construído, testado e pronto a lançar (micro-SaaS, apps com IA, jogos, automações), com prova de procura, portefólio de apostas e critérios para matar ou continuar. |
| [`descobrir-oportunidades`](skills/negocio-e-marketing/descobrir-oportunidades/SKILL.md) | Encontrar e validar ideias de negócio, produto, app ou jogo: pesquisar procura real e lacunas de mercado, gerar ideias pontuadas e reduzi-las a uma aposta testável numa semana. |
| [`estrategia-e-painel-critico`](skills/negocio-e-marketing/estrategia-e-painel-critico/SKILL.md) | Criar ou testar uma estratégia de negócio ou plano de produto: premissas, modelo de negócio, unit economics, go-to-market, e um painel de críticos (investidor, cliente, operador, cético) que dá um veredicto. |
| [`precos-e-monetizacao`](skills/negocio-e-marketing/precos-e-monetizacao/SKILL.md) | Decidir preços, planos, ofertas, paywalls e modelo de monetização de SaaS, serviços, apps ou jogos (Steam, mobile, Roblox), incluindo quando subir preços e como testar. |
| [`copy-e-conversao`](skills/negocio-e-marketing/copy-e-conversao/SKILL.md) | Escrever, rever ou otimizar textos de páginas (home, landing, preços, loja Steam/App Store) e aumentar conversões: proposta de valor, títulos, CTAs, provas sociais, formulários e testes A/B. |
| [`seo-e-ia-seo`](skills/negocio-e-marketing/seo-e-ia-seo/SKILL.md) | Auditar e melhorar SEO de um site (técnico, on-page, conteúdo, local) e a visibilidade em respostas de IA (Google AI Overviews, ChatGPT, Perplexity, Claude), incluindo schema JSON-LD. |
| [`lancamento-e-crescimento`](skills/negocio-e-marketing/lancamento-e-crescimento/SKILL.md) | Planear o lançamento de um produto, app, site ou jogo e o crescimento depois: canais próprios/alugados/emprestados, redes sociais, conteúdo, email, comunidades, Product Hunt e Steam (wishlists, Next Fest). |
| [`operacao-negocio`](skills/negocio-e-marketing/operacao-negocio/SKILL.md) | Gerir um negócio, produto ou canal que já está a funcionar: ciclo semanal, pontuação de saúde, gargalo principal, experiências, automações seguras, retrospetiva e coordenação das skills de negócio e marketing. |

### [🏭 Engenharia](skills/engenharia) — 1 skills

Peças técnicas e fabrico.

| Skill | Para que serve |
| --- | --- |
| [`pecas-plastico-3d`](skills/engenharia/pecas-plastico-3d/SKILL.md) | Modelar peças de plástico em CAD, prepará-las para moldagem por injeção (DFM, ângulos de saída, espessuras, nervuras, moldes) ou para impressão 3D (FDM/resina, tolerâncias, orientação, materiais, slicer), com exportação STEP/STL/3MF. |

## Instalação

**Claude Code:** copiar as pastas das skills que quiseres (as pastas de área são só organização) para `~/.claude/skills/` (todas as sessões) ou para `.claude/skills/` dentro de um projeto.

```bash
git clone https://github.com/guiponte/claude-skills-pt.git
cp -r claude-skills-pt/skills/*/* ~/.claude/skills/        # todas
cp -r claude-skills-pt/skills/jogos/* ~/.claude/skills/    # só uma área
```

**Claude (app e claude.ai):** cria um ZIP de cada skill e carrega-o nas definições de skills da tua conta.

```bash
./scripts/empacotar.sh          # cria dist/<skill>.zip para cada skill
```

Depois disso não precisas de as chamar: o Claude usa a skill certa quando o pedido encaixa na descrição. Também podes pedir uma pelo nome ("usa a skill debugging-sistematico").

## Estrutura

```
skills/
  <área>/             # jogos, desenvolvimento, design-e-qualidade, negocio-e-marketing, engenharia
    README.md         # índice da área
    <nome-da-skill>/
      SKILL.md        # nome, descrição (quando usar) e instruções
scripts/
  empacotar.sh    # gera os ZIP para carregar no Claude
```

## Contribuir

Contribuições são bem-vindas: novas skills, correções, exemplos ou traduções. Lê o [CONTRIBUTING.md](CONTRIBUTING.md).

## Créditos

- A skill `especialista-jogos` usa o pack open-source [awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) (Apache-2.0), que é descarregado na altura e não está incluído neste repositório.
- Algumas skills referem skills oficiais da Anthropic (`frontend-design`, `xlsx`, `docx`...), que não estão incluídas aqui.

## Licença

[MIT](LICENSE) © 2026 guiponte
