---
name: "acessibilidade"
description: "Usar para auditar e corrigir a acessibilidade de sites, apps e jogos: WCAG 2.2 AA com axe-core e Playwright, teclado, leitores de ecrã, contraste, movimento, formulários, apps móveis e opções de acessibilidade em jogos."
---

# Acessibilidade

Baseada nas WCAG 2.2 e na metodologia WCAG-EM do W3C, no axe-core (Deque, MPL-2.0) e nas Game Accessibility Guidelines. Complementa `revisao-design-visual` (estética) e `qa-webapp-playwright` (funcionalidade).

**Limite honesto:** as ferramentas automáticas apanham apenas uma parte dos problemas (cerca de um terço). O resto exige verificação manual: teclado, leitor de ecrã, zoom e julgamento. Nunca declarar "conforme WCAG" só com um scan automático. Testes com leitores de ecrã reais (NVDA, VoiceOver, TalkBack) são feitos pelo utilizador ou por utilizadores; aqui verifica-se a árvore de acessibilidade.

## 1. Âmbito (WCAG-EM simplificado)
Alvo: WCAG 2.2 nível AA. Amostra: páginas/ecrãs principais, um de cada tipo de template, e os fluxos completos (registo, login, compra/reserva, definições, formulário de contacto, menu de jogo).

## 2. Scan automático (web)
```bash
npm i -D @axe-core/playwright playwright
```
```js
import { chromium } from 'playwright';
import AxeBuilder from '@axe-core/playwright';
const b = await chromium.launch(); const page = await b.newPage();
await page.goto(URL); await page.waitForLoadState('networkidle');
const r = await new AxeBuilder({ page }).withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']).analyze();
console.log(JSON.stringify(r.violations.map(v => ({id:v.id, impact:v.impact, help:v.help, nodes:v.nodes.map(n=>n.target)})), null, 2));
await b.close();
```
Correr também depois de abrir menus, modais e estados de erro (o scan só vê o que está no DOM). Lighthouse (categoria accessibility) como segunda opinião. Para CI: um teste por página-chave que falha com violações críticas/sérias.

## 3. Verificações manuais (scriptadas onde possível)
- **Teclado**: tudo alcançável com Tab/Shift+Tab, ordem lógica, foco **visível** e não tapado por elementos fixos, Enter/Espaço ativam, Esc fecha modais, foco preso dentro do modal e devolvido ao fechar, link "saltar para o conteúdo".
- **Semântica**: um `h1`, títulos sem saltos, landmarks (`header`, `nav`, `main`, `footer`), botões são `<button>` e links são `<a>`, ARIA só quando o HTML nativo não chega (ARIA errada é pior que nenhuma). Ler a árvore com `page.accessibility.snapshot()` / `ariaSnapshot`.
- **Texto alternativo**: imagens informativas com `alt` descritivo; decorativas com `alt=""`; ícones-botão com nome acessível.
- **Formulários**: `label` associado, erros em texto junto ao campo e anunciados (`aria-describedby`, `aria-live`), sem depender só da cor, `autocomplete` nos campos pessoais, não exigir copiar códigos de forma cognitivamente difícil (WCAG 2.2: autenticação acessível).
- **Contraste**: texto 4,5:1 (grande 3:1), componentes e foco 3:1; nunca informação só por cor.
- **Zoom e reflow**: 200% de zoom sem perda; 320 px de largura sem scroll horizontal; espaçamento de texto aumentado sem cortes.
- **Alvos de toque** ≥ 24×24 px (WCAG 2.2 AA), idealmente 44×44.
- **Movimento**: respeitar `prefers-reduced-motion`; nada a piscar mais de 3 vezes por segundo; carrosséis e vídeos com pausa.
- **Media**: legendas em vídeos, transcrição de áudio.
- **Idioma**: `lang` correto no `html` (e em trechos noutra língua).
- **Tempo**: limites de tempo ajustáveis ou desativáveis.

## 4. Apps móveis (Expo/React Native)
`accessibilityLabel`, `accessibilityRole`, `accessibilityState`, `accessibilityHint` com moderação; agrupar elementos relacionados; respeitar o tamanho de texto do sistema (sem `allowFontScaling={false}`); ordem de foco; contraste; alvos 44pt/48dp. Teste com VoiceOver/TalkBack feito pelo utilizador no telemóvel.

## 5. Jogos (Unity, Roblox, web)
- Remapear todos os controlos; alternativas a premir repetidamente ou manter premido (toggle); jogável só com uma mão quando possível; sensibilidade ajustável.
- Legendas (com quem fala, tamanho e fundo ajustáveis) e indicadores visuais para sons importantes.
- Modos para daltonismo que não dependem só de filtros (formas/ícones além da cor); contraste do HUD.
- Opções de redução de shake, flashes, motion blur e campo de visão (ver `game-feel-polimento`); avisos de fotossensibilidade.
- Dificuldade ajustável e assistências (mira, tempo mais lento, saltar puzzles), pausa em qualquer momento, guardar frequentemente.
- Menus navegáveis por comando e teclado; texto escalável; leitores de ecrã nos menus quando o motor permite (Unity: pacotes de acessibilidade do sistema; Roblox: seguir as opções nativas).
- Unity/Roblox não têm scan automático equivalente: checklist manual com capturas.

## 6. Corrigir
Por ordem de impacto (crítico: bloqueia uma tarefa → sério → moderado → menor), correção no código, novo scan e nova verificação manual do ponto. Preferir corrigir componentes partilhados (corrige tudo de uma vez).

## Saída
Relatório: âmbito e amostra, resultados automáticos (por regra e critério WCAG), resultados manuais, problemas por gravidade com evidência e correção, o que foi corrigido e verificado, e o que precisa de teste com tecnologias de apoio reais. Para sites públicos na UE, lembrar que a Diretiva/Lei Europeia de Acessibilidade pode aplicar-se a alguns produtos e serviços — confirmar o âmbito com fonte oficial.