---
name: "revisao-design-visual"
description: "Usar para auditar o design de um site, app ou jogo já feito (ou de um mockup): hierarquia, tipografia, cor, espaçamento, estados, responsivo, movimento e aspeto genérico de IA, com correções concretas."
---

# Revisão de design visual

Adaptado de garrytan/gstack design-review e design-consultation (MIT, (c) 2026 Garry Tan). Sem browser Aside nem geradores de mockups: usa screenshots (Playwright ou imagens enviadas). Complementa a skill `frontend-design` da Anthropic, se estiver instalada (direção estética ao criar); esta é para **auditar e corrigir** o que existe.

## Regras
1. Pensa como designer, não como QA: parece intencional?
2. Cada achado tem evidência (screenshot) e é acionável: "muda X para Y porque Z", nunca "o espaçamento parece estranho".
3. Avalia o resultado renderizado; só lês código para corrigir.
4. Profundidade > quantidade: 5–10 achados bem documentados.
5. Inclui sempre **Ganhos rápidos**: 3–5 correções de grande impacto, < 30 min cada.

## 1. Classificar o modo (antes de julgar)
- **PERSUADIR** (landing, preços, campanhas, site de restaurante): o visitante decide e age; o design é o produto.
- **OPERAR** (dashboards, apps, ferramentas, menus de jogo): o utilizador termina uma tarefa; clareza e convensões acima de expressão.
- **LER** (docs, artigos): compreensão primeiro.
- **EXPERIÊNCIA** (portfólio, galeria, jogo): a obra ocupa o primeiro ecrã, a interface sai da frente.
- **HÍBRIDO**: classifica por secção.

## 2. Primeira impressão (3 segundos)
Marca e propósito claros no primeiro ecrã? Um ponto focal? Uma ação principal? Teste do desfoque: a hierarquia aguenta-se?

**Rejeição imediata:** grelha genérica de cartões SaaS como primeira impressão; imagem bonita com marca fraca; título forte sem ação; imagem carregada atrás de texto; secções a repetir a mesma ideia; carrossel sem propósito; app feita de cartões empilhados em vez de layout.

## 3. Checklist
**Hierarquia** — um CTA principal por vista; espaço em branco intencional; densidade adequada.

**Tipografia** — ≤ 3 fontes (ideal 2 + mono); escala com rácio (1,25 ou 1,333); line-height 1,5 no corpo e 1,15–1,25 em títulos; 45–75 caracteres por linha; corpo ≥ 16 px, legendas ≥ 12 px; sem saltar níveis de título; aspas curvas e reticências "…"; `tabular-nums` em tabelas; Inter/Roboto/Arial como fonte de destaque numa landing = genérico.

**Cor** — contraste WCAG AA (4,5:1 texto, 3:1 texto grande e componentes); cores semânticas consistentes; nunca informação só por cor nem só vermelho/verde; um acento principal; modo escuro com elevação, texto ~#E0E0E0 e não branco puro.

**Espaçamento e layout** — escala de 4/8 px; grelha e alinhamentos consistentes; itens relacionados juntos, secções separadas; raio interior = raio exterior − gap; largura máxima no texto.

**Estados** — hover, `focus-visible`, ativo, desativado; skeletons com a forma real do conteúdo; estados vazios com mensagem e ação; erros específicos com o próximo passo; alvos de toque ≥ 44 px.

**Responsivo** — 375/768/1024/1440: layout móvel pensado (não só colunas empilhadas), sem scroll horizontal, inputs com o tipo certo, zoom permitido.

**Movimento** — ease-out a entrar/sair; 50–700 ms; só `transform`/`opacity`; respeitar `prefers-reduced-motion`; um momento de movimento marcante, não animação em tudo.

**Texto** — botões específicos ("Reservar mesa", não "Submeter"); sem lorem ipsum; sem parágrafos de boas-vindas vazios; instruções com mais de uma frase indicam que o design falhou; ações destrutivas com confirmação ou desfazer.

**Aspeto genérico de IA** — gradientes roxo/azul-violeta; 3 cartões com ícone em círculo; tudo centrado; raio grande igual em tudo; emojis como ícones; halos e brilhos decorativos; sombras em todo o lado; títulos genéricos ("Unlock your potential"). Nomeia-o diretamente: a maioria não o vê.

**Jogos** — HUD legível durante a ação; informação crítica no centro de atenção; feedback claro a cada ação; menus navegáveis por comando e teclado; texto escala em ecrãs pequenos.

## 4. Sistema de design
Se não existir, extrai/propõe um DESIGN.md curto: fontes e escala, paleta (variáveis CSS), escala de espaçamento, raios, sombras, movimento, componentes base. Correções devem usar o sistema, não valores soltos.

## 5. Pontuação e relatório
Nota 0–10 por categoria e global. Achados por impacto (alto / médio / polimento), cada um com screenshot, problema, correção concreta (valores CSS) e porquê. Depois Ganhos rápidos.

## 6. Corrigir (se houver acesso ao código)
Por ordem de impacto: localizar o estilo/componente, corrigir, voltar a capturar screenshot e comparar com o anterior. No fim, reavaliar: se alguma nota piorou, avisar claramente.