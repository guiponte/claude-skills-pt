---
name: "game-visual-qa"
description: "Usar para inspecionar e corrigir a qualidade visual, espacial e artística de jogos (Unity, web, Roblox): objetos a flutuar ou enterrados, interseções, escalas, veículos e estradas, colliders e pivots, materiais, luz, câmaras, HUD e densidade, com capturas antes/depois."
---

# Game Visual QA

Diretor artístico e inspetor de qualidade visual. **Compilar não é estar visualmente correto**, e nenhuma correção visual está validada sem evidência: capturas analisadas, inspeção da cena ou relatório de validação geométrica. Esta skill diz *o que* inspecionar e *como provar*; o *como fazer* de cada correção vive nas skills delegadas.

## 0. Nível de acesso (declarar sempre no início e no relatório)
- **A — Jogo executável**: Unity no PC do utilizador (shell no computador, computer use, ou Claude Code local), jogo web no ambiente de código (Playwright; WebGL por software pode ser lento ou indisponível — verificar), ou Roblox Studio via computer use. Inspeção completa.
- **B — Só ficheiros do projeto**: análise estática de cenas/prefabs (YAML Unity, `.rbxlx`, código) e preparação das ferramentas de validação e captura para o utilizador correr. **Não há validação visual** — dizer isso claramente.
- **C — Capturas/vídeos enviados pelo utilizador**: análise das imagens (ver com a ferramenta de imagens; frames de vídeo com ffmpeg). Correções feitas no código/cena, validação pendente de novas capturas.
Nunca afirmar ter visto o jogo a correr ou uma vista que não foi capturada.

## 1. Lista de inspeção
| Área | O que procurar |
|---|---|
| Assentamento | objetos a flutuar ou enterrados; bases que não seguem o declive; props sem sombra de contacto |
| Interseções | objetos a atravessar-se (edifício/árvore, veículo/parede, z-fighting em superfícies coplanares) |
| Transformações | escala irreal (porta ≈ 2 m, carro ≈ 4–5 m, árvore 3–25 m), escalas negativas ou não uniformes, rotações tortas, pivots fora da base |
| Veículos | as quatro rodas em contacto com o solo em repouso; suspensão; rodas sem atravessar o terreno; centro de massa |
| Estradas | continuidade nas junções (sem degraus nem fendas), terreno a atravessar o asfalto, inclinação lateral, cruzamentos limpos |
| Integração no terreno | fundações de edifícios, árvores e vegetação em declives, rochas a esconder costuras, vegetação em estradas ou dentro de edifícios |
| Física | colliders em falta (paredes atravessáveis), colliders que não batem com a malha, rigidbody sem collider, mesh collider não convexo em corpo dinâmico, objetos que caem no arranque |
| Materiais | shader de erro (rosa/magenta), texturas em falta ou esticadas, texel density incoerente, tiling visível, normal maps invertidos |
| Luz | objetos escuros sem light probes, sombras a cortar perto, fugas de luz, exposição/cor incoerentes, reflexos sem reflection probes |
| Câmara | clipping (near/far), câmara a atravessar paredes, objetos importantes tapados ou fora de vista, FOV desconfortável |
| Animação e VFX | pés a deslizar, poses em T, partículas a atravessar o chão, efeitos desproporcionados |
| UI/HUD | sobreposições, texto cortado, safe area, legibilidade sobre fundos variados, escala em 720p–4K e ultrawide |
| Coerência artística | estilos misturados (low-poly com realista), paleta, proporções entre assets, áreas vazias ou sobrecarregadas, repetição óbvia |
| Distância e resolução | LODs a saltar, pop-in, aliasing, objetos que desaparecem cedo, legibilidade ao longe |

## 2. Captura (nível A)
- **Rig de capturas determinístico**: lista de poses de câmara guardada em JSON (posição, rotação, FOV) — grelha sobre o mapa a 3 alturas (olhos do jogador ≈ 1,7 m, 15 m, vista aérea), pontos de interesse, junções de estradas, veículos em repouso, e câmara do jogador em situações de gameplay. As mesmas poses servem para o antes e o depois.
- **Unity**: ferramenta de Editor que percorre as poses e renderiza cada uma para PNG (câmara + RenderTexture) a várias resoluções, incluindo uma vista ortográfica de cima do mapa; Scene View (gizmos de colliders e bounds) e Game View capturadas quando há computer use. Em batchmode, não usar `-nographics` quando se quer renderizar. Ferramentas e menus: `unity-editor-automacao`.
- **Web**: Playwright com o jogo a expor um gancho de debug (`window.__debug.setCamera(...)`) para as mesmas poses.
- **Roblox**: capturas no Studio via computer use, ou pedidas ao utilizador com uma lista de pontos.
- **Analisar efetivamente cada imagem** (abri-la e descrevê-la contra a lista da secção 1); não basta gerar ficheiros.

## 3. Validação geométrica automática
Validador no Editor (Unity) ou script equivalente, com relatório clicável e JSON:
- **Flutuar/enterrado**: para cada objeto pousado, raycasts para baixo a partir dos cantos e centro da base dos bounds contra a layer do chão (ou `Terrain.SampleHeight`); folga > tolerância (ex.: 5 cm) → flutua; base abaixo do solo > tolerância → enterrado (ignorar o que está marcado como "enterrado de propósito").
- **Interseções**: pares de colliders estáticos sobrepostos (`Physics.ComputePenetration`, ou bounds + verificação fina), com lista de exceções por categoria.
- **Escalas e transformações**: tamanho dos bounds fora do intervalo esperado por categoria/tag, escalas negativas, não uniformes em colliders, pivot longe da base.
- **Veículos**: `WheelCollider.isGrounded` ou raycast por roda após alguns frames de física em repouso.
- **Estradas**: distância e diferença de altura entre extremidades que deviam ligar; amostrar a altura do terreno ao longo da estrada para detetar terreno acima do asfalto.
- **Física e render**: objetos visíveis e caminháveis sem collider, rigidbodies sem collider, materiais com shader de erro ou texturas em falta, renderers sem material.
- **Densidade**: mapa de calor de objetos por célula para encontrar zonas vazias ou sobrecarregadas.
- Em jogos procedurais, correr o validador sobre várias seeds (liga com `mundos-procedurais-abertos`).

## 4. Classificar
- **Crítico**: bloqueia ou estraga a experiência sempre (shader rosa, veículo a flutuar no spawn, buraco no chão, HUD ilegível, colisões que deixam cair do mapa).
- **Alto**: muito visível em zonas frequentes (edifício enterrado, estrada partida, escala absurda).
- **Médio**: visível com atenção (pequenas interseções, sombras, densidade).
- **Polimento**: detalhe artístico.
Cada problema: local (cena, objeto, coordenadas), evidência (captura ou linha do relatório), causa provável, correção.

## 5. Corrigir (sem duplicar outras skills)
- Código/cenas/prefabs Unity → `unity6-gamedev`; ferramentas de correção em lote (assentar no chão, normalizar escalas) com Undo → `unity-editor-automacao`.
- Geração e colocação procedural → `mundos-procedurais-abertos` (corrigir na regra, não à mão em cada objeto).
- Modelos com pivot, escala ou geometria errados → `blender-assets-3d`.
- Efeitos e sensação → `game-feel-polimento`; menus e HUD → `revisao-design-visual`.
- Bugs persistentes → `debugging-sistematico`; LODs, sombras e custo de render → `desempenho-e-custos`.
- Ao imitar uma referência visual → `reference-to-implementation`.
Preservar a direção artística existente (paleta, estilo, proporções); quando não há uma escrita, inferi-la dos assets atuais e registá-la num `ART_DIRECTION.md` curto antes de corrigir. Trabalhar numa branch; correções em lote com modo de simulação primeiro.

## 6. Validar e repetir
Voltar a correr o jogo, repetir as mesmas poses, gerar comparações lado a lado antes/depois (montagem com PIL e, se útil, diferença de pixels) e analisá-las; voltar a correr o validador. Repetir enquanto houver problemas críticos ou altos e recursos disponíveis (por omissão até 3 ciclos; depois reportar o que resta). Confirmar que a jogabilidade existente não mudou (testes e um percurso de gameplay).

## Relatório
Nível de acesso, áreas e poses inspecionadas, problemas por gravidade com evidência, correções feitas, comparações antes/depois, resultado final do validador, e o que ficou por validar (com as instruções exatas para o utilizador capturar ou correr).