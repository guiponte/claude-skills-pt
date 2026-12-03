---
name: "desempenho-e-custos"
description: "Usar para medir e otimizar velocidade (Core Web Vitals, backend, bundles, FPS em jogos) e reduzir custos de servidores, cloud e APIs de IA, com medições antes e depois."
---

# Desempenho e custos

Adaptado de garrytan/gstack benchmark (MIT, (c) 2026 Garry Tan) e gamedev-skills/awesome-gamedev-agent-skills performance-optimization (Apache 2.0). A parte de custos foi acrescentada nesta adaptação.

**Regra:** medir → encontrar o gargalo → mudar uma coisa → medir outra vez. Nada de otimizar às cegas. Toda a afirmação de melhoria leva números antes/depois.

## 1. Web — medir
Com Playwright, lê as métricas de navegação (3 corridas, usa a mediana):
```python
m = page.evaluate("""() => { const n = performance.getEntriesByType('navigation')[0];
  const fcp = performance.getEntriesByName('first-contentful-paint')[0];
  return { ttfb: n.responseStart - n.requestStart, fcp: fcp?.startTime,
           domInteractive: n.domInteractive, load: n.loadEventEnd,
           bytes: performance.getEntriesByType('resource').reduce((s,r)=>s+(r.transferSize||0), n.transferSize) } }""")
```
LCP: `PerformanceObserver` com `largest-contentful-paint` e `buffered: true`. Se o Lighthouse estiver disponível (`npx lighthouse URL --output json`), usa-o.

Alvos (Google): **LCP < 2,5 s, INP < 200 ms, CLS < 0,1**, TTFB < 0,8 s.

Guarda os valores como **baseline** (JSON) e compara depois de cada mudança: regressão > 10% é um aviso, > 25% é bloqueante.

## 2. Web — correções mais comuns
- **Imagens**: WebP/AVIF, `width`/`height` definidos (CLS), `loading="lazy"` abaixo da dobra, `fetchpriority="high"` na imagem LCP, `srcset`.
- **Fontes**: auto-alojadas, `font-display: swap`, subset, preload só da principal.
- **JS**: analisar o bundle (`vite build --mode analyze`, `source-map-explorer`), code-splitting por rota, remover dependências pesadas (moment → date-fns/Intl), `defer` em scripts de terceiros.
- **CSS**: crítico inline, remover não usado.
- **Cache/CDN**: ficheiros com hash + `Cache-Control: max-age=31536000, immutable`; HTML com revalidação; compressão Brotli.
- **Sites simples** (ex.: restaurantes): HTML estático num CDN grátis bate qualquer CMS em velocidade e custo.

## 3. Backend e base de dados
- Mede primeiro (logs de tempo por endpoint, `EXPLAIN ANALYZE`).
- N+1 → eager loading; índices nas colunas de `WHERE`/`JOIN`/`ORDER BY`; paginação por cursor.
- Cache (memória/Redis) para leituras repetidas, com invalidação clara.
- Trabalho pesado fora do pedido (filas/jobs). I/O assíncrono sem bloquear.

## 4. Jogos (Unity, Roblox, web)
- Orçamento por frame: 16,6 ms (60 FPS), 33,3 ms (30 FPS). Mede com o profiler do motor (Unity Profiler / Roblox MicroProfiler / DevTools Performance) **num build**, não só no editor.
- Descobre se é CPU ou GPU antes de mexer.
- CPU: nada pesado em `Update`/`Heartbeat` por objeto; cache de referências (`GetComponent` fora do ciclo); pooling em vez de criar/destruir; evitar alocações por frame (GC); física com menos colliders e layers de colisão.
- GPU: draw calls (batching, atlases, instancing), overdraw de transparências, LOD, resolução de sombras e texturas.
- Memória/tamanho: compressão de texturas e áudio, Addressables/streaming.

## 5. Custos
Faz primeiro um inventário: cada serviço, plano, custo mensal, uso real. Depois:
- **Cloud/servidores**: desligar o que não é usado; dimensionar pelo uso real; escalar a zero (serverless) para tráfego baixo; tiers gratuitos (Cloudflare Pages, GitHub Pages, Vercel/Netlify hobby) para sites estáticos; alertas de orçamento.
- **Base de dados e armazenamento**: limpar dados e logs antigos, políticas de ciclo de vida, cuidado com custos de saída de dados (egress).
- **APIs de IA (LLM)**:
  - modelo mais pequeno para tarefas simples, maior só onde a qualidade o exige (roteamento);
  - prompt caching de prefixos fixos (system prompt, documentos);
  - Batch API para trabalho não urgente (desconto típico de ~50%);
  - limitar `max_tokens`, cortar contexto inútil, resumir histórico;
  - guardar em cache respostas a pedidos repetidos;
  - registar tokens e custo por funcionalidade para saber onde vai o dinheiro.
- **Pipelines automáticos** (vídeo, conteúdo, trading): limites de gastos por dia, contadores de chamadas, paragem automática em loops.

Confirma preços atuais nas páginas oficiais antes de recomendar; mudam com frequência.

## Relatório
Tabela antes/depois por métrica (ou €/mês), o que mudou, o que fica por fazer ordenado por impacto/esforço, e os 3–5 ganhos rápidos (< 30 min cada).