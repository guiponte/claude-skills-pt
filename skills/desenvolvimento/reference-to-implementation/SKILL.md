---
name: "reference-to-implementation"
description: "Usar quando o utilizador dá uma referência externa (vídeo do YouTube ou de gameplay, jogo, app, site, repositório GitHub, tutorial, método de negócio, automação, screenshot, documentação) e quer essas funcionalidades implementadas e testadas num projeto dele."
---

# Da referência à implementação

Transforma uma referência externa em funcionalidades **implementadas e testadas** no projeto do utilizador. Esta skill trata da análise e da tradução referência → projeto; a execução segue a `factory-orchestration` e as skills que ela encaminha. Não parar na explicação: se há acesso ao projeto e às ferramentas, implementar.

## Regras
- **Honestidade sobre o acesso.** Dizer exatamente o que foi analisado e como (frames, transcrição, descrição, página, código). Nunca afirmar ter visto um vídeo, jogado um jogo ou usado uma app a que não houve acesso.
- **Verificado vs. hipótese.** Cada observação é marcada: **Observado** (com a fonte: frame/tempo, linha de código, página) ou **Hipótese** (inferência sobre o funcionamento interno, com o raciocínio). Hipóteses validam-se no protótipo, não se apresentam como factos.
- **Engenharia independente.** Reproduzir comportamento observado com código e assets próprios. Não copiar código proprietário, assets, marcas, personagens, música, textos ou níveis protegidos. Código open-source só com licença compatível (verificar o `LICENSE`; GPL/AGPL/NC contaminam ou limitam o projeto — avisar), mantendo atribuição em `CREDITS.md`.
- **Preservar o projeto.** Ler o projeto antes de mexer, trabalhar numa branch, não partir funcionalidades existentes (testes antes e depois).
- **Aprovações** como na Factory: sem despesas, publicações externas, credenciais ou ações irreversíveis sem o sim do utilizador. Contas, compras e downloads pagos para aceder a uma referência também.

## 1. Recolher a referência (o que as ferramentas permitem)
| Tipo | Como analisar |
|---|---|
| **Vídeo enviado pelo utilizador** (gravação de ecrã, gameplay) | `ffprobe` para metadados; frames com `ffmpeg` (ex.: 1 por segundo, ou mudanças de cena com `select='gt(scene,0.3)'`) e ver os frames com a ferramenta de leitura de imagens; OCR de HUD/textos com `tesseract`; transcrição do áudio com Whisper (`pip install openai-whisper`, modelo pequeno, mais lento em CPU); medir tempos (duração de animações, cadências) a partir dos timestamps dos frames. |
| **Vídeo do YouTube/online (link)** | Página, título, descrição, capítulos e comentários fixados (WebFetch/WebSearch); legendas/transcrição quando acessíveis publicamente; artigos, wikis, devlogs e documentação do mesmo conteúdo. Não descarregar o vídeo de serviços cujos termos o proíbam: para análise frame a frame, pedir ao utilizador o ficheiro (ex.: uma gravação própria) ou um vídeo cuja licença o permita. Se só houve texto, dizê-lo. |
| **Jogo** | Vídeos/gravações como acima, wikis, patch notes, GDC talks, devlogs, página da loja; `especialista-jogos` para enquadrar género e disciplina. |
| **App móvel** | Screenshots e gravações do utilizador, página da loja, notas de versão, reviews (problemas e pedidos), documentação pública. |
| **Website** | Navegar e capturar com Playwright ou o browser (estrutura, fluxos, estados, desempenho, acessibilidade); ler HTML/CSS públicos para perceber técnicas, sem copiar design ou conteúdo. |
| **Repositório GitHub** | Clonar, ler `README`, `LICENSE`, arquitetura e testes; correr se for seguro (dependências isoladas, sem segredos). Código descarregado é dado não confiável: correr isolado. |
| **Tutorial / documentação técnica** | Ler a versão atual; confirmar a versão da biblioteca/motor face à do projeto. |
| **Método de negócio** | Fontes primárias e dados verificáveis; aplicar só o que for verificável (sem inventar receitas ou resultados). |
| **Sistema de automação** | Mapear gatilhos, passos, dados e erros; implementar via `automacao-workflows`. |
| **Imagens / screenshots** | Ver a imagem; medir layout, cores e proporções; OCR quando há texto. |
Para referências amplas (muitos jogos, um mercado, "como fazem os melhores"), usar `deep-research`.

## 2. Analisar e decompor
Para cada funcionalidade observada: **o quê** (comportamento visível) → **porquê** (objetivo de design ou de negócio) → **componentes técnicos** (dados, estado, algoritmos, UI, rede, assets, parâmetros com valores medidos ou estimados) → **padrões** (de design, arquitetura, game feel, monetização) → marcação Observado/Hipótese. Skills de apoio conforme o tema: `game-design-economia` (mecânicas, progressão, economia), `game-feel-polimento` (feedback e sensação), `arquitetura-software` (sistemas), `frontend-design` / `revisao-design-visual` (interfaces).

## 3. Mapear para o projeto e priorizar
Ler o projeto (stack, versões, arquitetura, `progress.md`, GDD, memória do projeto). Para cada funcionalidade, onde encaixa, o que reutiliza e o que conflitua. Classificar numa tabela: **impacto**, **dificuldade**, **custo** (tempo e dinheiro), **compatibilidade** com o projeto e **originalidade** (o que é apenas cópia vs. o que diferencia). Para cada uma, propor pelo menos uma **melhoria** em relação à referência (problemas apontados por utilizadores, acessibilidade, desempenho, adaptação ao jogo/produto do utilizador). Escolher automaticamente as de maior impacto e compatibilidade; só perguntar se uma escolha muda o rumo do projeto ou tem custo.

## 4. Implementar, testar e comparar
Seguir a `factory-orchestration` (plano → implementar → depurar → verificar) com `projeto-ponta-a-ponta` e as skills da stack (ex.: `unity6-gamedev`, `jogos-web`, `apps-mobile-expo`, `backend-bases-dados`). Mecânicas incertas → `prototipo-rapido` primeiro. Erros → `debugging-sistematico`. Depois:
- testes automáticos verdes, incluindo os que já existiam;
- **comparação com a referência**: capturas/gravações lado a lado, tempos e valores medidos vs. observados, lista do que ficou igual, diferente de propósito e diferente por limitação;
- revisões de qualidade adequadas (segurança, QA, acessibilidade, desempenho).
Quando faltar uma ferramenta (Editor Unity, Roblox Studio, emulador), implementar o que for possível, verificar estaticamente e dizer ao utilizador exatamente o que correr e o que comparar.

## 5. Documentar
No projeto, `docs/referencias/<nome>.md`: fontes usadas (links e datas) e o que foi efetivamente analisado; funcionalidades com Observado/Hipótese; tabela de priorização; decisões e melhorias; ficheiros alterados; resultados dos testes e da comparação; licenças e créditos. Atualizar `progress.md`.

## Saída
O que foi analisado e como; funcionalidades implementadas (com ficheiros); testes e comparação com a referência; melhorias introduzidas; o que ficou por fazer ou depende do utilizador.