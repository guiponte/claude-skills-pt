---
name: "analytics-metricas"
description: "Usar para definir o que medir num produto, site, app ou jogo e montar a medição: métricas e KPIs, plano de eventos, instrumentação respeitando o RGPD, funis, coortes e retenção, telemetria de jogos, dashboards e validação dos dados."
---

# Analytics e métricas

Adaptado de coreyhaines31/marketingskills (analytics, conversion-tracking; MIT, (c) 2025 Corey Haines), alargado a produto e jogos. A análise de dados já recolhidos (queries, estatística, gráficos) fica com o plugin `data` da Anthropic, se estiver instalado (analyze, statistical-analysis, build-dashboard, validate-data); esta skill trata de **decidir o que medir e montar a recolha**.

## Princípios
1. **Medir para decidir**: cada evento responde a uma pergunta que muda uma decisão. Nada de métricas de vaidade.
2. **Começar pelas perguntas**, depois as métricas, depois os eventos.
3. **Nomes consistentes** e documentados antes de implementar.
4. **Calcular, não estimar "a olho"**: totais e taxas sempre por script/folha a partir das linhas, com uma verificação cruzada independente.
5. **Janelas iguais** no numerador e no denominador; coortes ainda dentro da janela de observação são "pendentes", não falhas.
6. **Privacidade primeiro** (`privacidade-rgpd`): tracking não essencial só com consentimento; sem dados pessoais nos eventos (IDs internos, nunca emails); retenção definida.

## 1. Métricas
- **Métrica norte** (o valor entregue: reservas feitas, partidas completas, fotos guardadas) + 3–5 de suporte.
- Funil AARRR: aquisição → ativação (o momento "aha") → retenção (D1/D7/D30) → receita (conversão, ARPU, LTV) → recomendação.
- Definição escrita de cada métrica: fórmula, fonte, janela, exclusões (bots, testes internos), dono.
- **Jogos**: tempo até à primeira vitória, conclusão do tutorial, onde se desiste (nível/ecrã), duração de sessão, retenção D1/D7, economia (moeda ganha/gasta por nível, itens comprados), wishlists e conversão wishlist→venda (Steam), concorrentes de jogadores em live (TikTok Live Race).
- **Sites de negócios locais**: chamadas, cliques em "reservar", direções, formulários, origem do tráfego.

## 2. Plano de eventos (tracking plan)
Tabela única, versionada no repositório:
| Evento | Quando dispara | Propriedades | Pergunta que responde | Dono |
|---|---|---|---|---|
Convenção: `objeto_ação` no passado e em snake_case (`signup_completed`, `level_failed`, `booking_requested`); propriedades tipadas e limitadas (`level_id`, `plan`, `source`); poucos eventos bem definidos em vez de clicar em tudo. Eventos de sistema importantes (compra, subscrição) enviados **do servidor**, não do browser.

## 3. Ferramentas (escolher a mais simples que responde)
- Sites: Plausible/Umami (sem cookies, UE, simples) ou GA4 (gratuito, exige consentimento e configuração cuidadosa); Google Search Console para pesquisa.
- Produto/apps: PostHog (pode ser alojado na UE ou self-hosted; funis, coortes, feature flags, replays com máscaras).
- Jogos: Unity Analytics (UGS), GameAnalytics, ou eventos próprios para o backend; Roblox: AnalyticsService e Creator Dashboard; Steam: estatísticas do Steamworks.
- Conversões de anúncios (Meta, Google Ads): só com consentimento, preferindo envio server-side.
- Confirmar preços e limites atuais; planos pagos → aprovação.

## 4. Implementar
- Uma camada `track(evento, props)` no código que respeita o consentimento e valida o nome/propriedades contra o plano (falha em desenvolvimento se o evento não existir).
- Identidade: ID anónimo antes do login, ligar ao ID interno depois; nunca PII como ID.
- UTMs normalizados nas campanhas.
- Ambientes separados (dev/prod) ou filtro de tráfego interno.

## 5. Validar os dados
- Testar cada evento (Playwright para web: intercetar pedidos de analytics e verificar nome e propriedades; em apps/jogos, logs de debug).
- Comparar totais com uma fonte independente (pedidos na BD vs. eventos de compra); diferenças acima de ~5% investigam-se.
- Monitorizar quebras: evento que desaparece depois de um deploy.

## 6. Ler e decidir
- Funis com a janela e a definição escritas; coortes de retenção; segmentar só por dimensões com volume suficiente; para testes A/B, ver `copy-e-conversao`.
- Dashboards: poucos números com tendência e meta, numa ferramenta de dashboards (Looker Studio, Metabase, Grafana, PostHog) ou com o plugin `data` da Anthropic, se estiver instalado.
- Cada análise acaba numa recomendação ligada ao objetivo declarado, com o que cada opção ganha e perde.

## Saída
Definições de métricas, plano de eventos (tabela), código de instrumentação com consentimento, testes de validação, dashboard proposto, e o que ainda não é possível medir.