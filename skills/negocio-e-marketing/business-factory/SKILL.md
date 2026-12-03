---
name: "business-factory"
description: "Usar para encontrar oportunidades legítimas de receita digital e levá-las até um produto construído, testado e pronto a lançar (micro-SaaS, apps com IA, jogos, automações), com prova de procura, portefólio de apostas e critérios para matar ou continuar."
---

# Business Factory

Metodologia inspirada em iamzifei/show-me-the-money (pipeline completo, cinco filtros, "cunha mínima", painel de críticos, "provisionar tudo"; CC BY-NC 4.0, (c) 2026 iamzifei — https://github.com/iamzifei/show-me-the-money). Reescrita e adaptada; uso pessoal no próprio negócio, sem redistribuição nem revenda, conforme a licença e a nota comercial do autor.

Esta skill é o **modo Business Factory** da `factory-orchestration`: decide *que* apostar, *quando* avançar e *quando* matar. O *como* de cada passo vive nas skills delegadas — não repetir as instruções delas aqui; carregá-las quando a fase chega.

**Objetivo:** da pesquisa a um produto implementado, testado, monetizável e pronto a lançar, com o mínimo de intervenção do utilizador. Não parar em ideias: **construir e testar sempre que as ferramentas o permitam.**

## Regras inegociáveis
1. **Nada inventado.** Procura, tamanho de mercado, preços da concorrência, receitas, conversões e resultados só com fonte verificável e data. Cada afirmação no registo de evidência (secção 3) tem uma etiqueta: **Verificado** (fonte + link + data), **Estimativa** (método e pressupostos explícitos, intervalo, nunca apresentada como facto) ou **Pressuposto** (a testar). Projeções financeiras são cenários com pressupostos visíveis, nunca promessas. Sem dados, escrever "sem dados".
2. **Só negócios legítimos**: sem spam, reviews ou testemunhos falsos, escassez falsa, scraping que viole termos, cópia de produtos/marcas, conteúdo enganoso, esquemas "ganhar dinheiro rápido", nada que dependa de enganar utilizadores ou plataformas. Respeitar regras das lojas e plataformas, RGPD (`privacidade-rgpd`) e licenças de terceiros.
3. **Aprovação humana explícita** (as regras completas estão na secção 6 da `factory-orchestration`): despesas, pagamentos e cobranças reais, **contratos e aceitação de termos** (contas em Stripe, lojas, plataformas, fornecedores), publicações externas (deploy em produção, lojas, redes, emails, anúncios), acesso a credenciais, e ações irreversíveis. Tudo fica preparado e agrupado num **pacote de aprovação** por fase.
4. **Não é aconselhamento financeiro, fiscal ou jurídico**; assinalar quando uma decisão pede um profissional (faturação, IVA em vendas digitais na UE, contratos).

## 1. Modos
- **Descobrir** ("encontra oportunidades"): produz um portefólio de 5–10 oportunidades pontuadas e recomenda 1–3 apostas.
- **Construir** ("avança com X" ou recomendação aceite): leva uma aposta pelas portas G1–G5.
- **Pipeline completo** ("faz tudo"): Descobrir → escolher a melhor aposta → Construir até G5, parando apenas nos pacotes de aprovação.
- **Iterar** (produto já vivo): passa para `operacao-negocio` e usa esta skill só para novas apostas.
Antes de começar, ler a memória e os projetos existentes do utilizador: reaproveitar ativos (código, audiência, competências, nichos já explorados) em vez de recomeçar do zero.

## 2. Critérios de seleção (pontuação 0–5 cada, com justificação)
| Critério | Peso | O que conta |
|---|---|---|
| Procura comprovada | 3 | comportamento real verificado: pessoas já pagam por alternativas piores, pesquisas, queixas recorrentes, pedidos explícitos, wishlists/downloads de produtos semelhantes |
| Concorrência analisada | 2 | concorrentes reais listados com preços e fraquezas (reviews); espaço claro para diferenciar; nem mercado vazio nem saturado |
| Custo inicial baixo | 2 | MVP com tiers gratuitos e ferramentas existentes; custo mensal até lançar estimado |
| Receita recorrente | 2 | subscrição, uso, renovação, ou catálogo que vende continuamente |
| Manutenção reduzida | 2 | pouco suporte, poucas dependências frágeis (APIs instáveis, scraping), sem operação manual diária |
| Executável com as ferramentas | 2 | construível e testável aqui com as skills e ferramentas disponíveis; MVP em 1–3 semanas |
| Distribuição | 2 | canal concreto para os primeiros 100 utilizadores (SEO, lojas, comunidades, marketplace, rede local) |
| Encaixe no utilizador | 1 | competências, ativos e contexto do utilizador (área técnica, projetos existentes, localização), interesse, tempo |
| Risco de plataforma/legal | −2 a 0 | dependência de uma plataforma, regulação, IP, dados sensíveis |

Preferências por omissão: micro-SaaS e ferramentas B2B de nicho, apps com IA que resolvem uma tarefa concreta, ferramentas de automatização (incl. templates n8n), jogos e produtos digitais (assets, templates, extensões), modelos recorrentes, baixa manutenção. Uma ideia só entra no portefólio com pelo menos 2 sinais de procura **Verificados**.

## 3. Estrutura de trabalho (ficheiros)
```
business-factory/
  PORTFOLIO.md            # oportunidades, pontuação, estado (ideia/validar/construir/pronto/morta), próxima ação
  <aposta>/
    BRIEF.md              # problema, cliente, cunha mínima, preço, critérios de matar, aprovações pendentes
    EVIDENCIA.md          # registo de afirmações com etiqueta Verificado/Estimativa/Pressuposto, fonte e data
    progress.md           # fase, feito, decisões, próximo passo
    produto/              # código/projeto
```
Estes ficheiros são a memória do processo entre sessões (ver gestão de contexto na Factory). O PORTFOLIO pode também ser uma Sheet para o utilizador acompanhar.

## 4. Portas (cada uma com entregável, verificação e decisão avançar / corrigir / matar)
**G0 — Descoberta** → `descobrir-oportunidades` (pesquisa real com fontes; `deep-research` para nichos amplos). Saída: PORTFOLIO pontuado. *Passa se* há ≥ 1 oportunidade com pontuação alta e ≥ 2 sinais Verificados.

**G1 — Estratégia e crítica** → `estrategia-e-painel-critico` + `precos-e-monetizacao`. Saída: cunha mínima, cliente-alvo concreto, preço inicial, unit economics como cenário, veredictos dos quatro críticos. *Mata se* há um 🔴 sem pivot plausível.

**G2 — Teste de procura barato** (antes de construir tudo): landing page com proposta, preço e lista de espera/pré-venda (`copy-e-conversao`, `frontend-design`), ou página "Em breve" (jogos), ou protótipo jogável (`prototipo-rapido`). Tudo construído e testado localmente; **publicar e divulgar exige aprovação**. Definir antes o sinal de sucesso e o prazo (ex.: X inscrições em 14 dias, valor a confirmar com o utilizador). Sem publicação aprovada, a aposta pode avançar para G3 marcada como "procura por validar".

**G3 — Construir o MVP** → `arquitetura-software` (esqueleto e escolhas aborrecidas) + `projeto-ponta-a-ponta` + skills da stack (`backend-bases-dados`, `ia-em-produtos`, `apps-mobile-expo`, `automacao-workflows`, skills de jogos). Âmbito da cunha mínima: a função principal, landing, autenticação, pagamento e o fluxo central; fora: painéis de administração, definições avançadas, equipas, app móvel (web primeiro, salvo se o produto for móvel). **Pagamentos em modo de teste** do fornecedor (ex.: chaves de teste da Stripe) em ambiente local; ativar cobranças reais, criar contas e aceitar termos = aprovação. `analytics-metricas` com o plano de eventos desde o início.

**G4 — Qualidade** → testes automáticos verdes, `revisao-codigo-seguranca`, `qa-webapp-playwright` (fluxo completo incluindo checkout de teste), `acessibilidade`, `privacidade-rgpd`, `desempenho-e-custos`, `revisao-design-visual`. *Passa só com evidência* (outputs dos testes, relatórios), nunca "deve funcionar".

**G5 — Pronto a lançar** → `deploy-infraestrutura` (staging funcional; produção preparada), `seo-e-ia-seo`, `lancamento-e-crescimento` (plano e conteúdos em rascunho), lojas (`publicar-jogo-steam-itch` / `apps-mobile-expo`), política de privacidade e termos em rascunho para revisão. Saída: **pacote de lançamento** à espera de aprovação: o que se publica, onde, custos mensais, contas/contratos a criar, o que é reversível. Depois do lançamento aprovado → `operacao-negocio`.

## 5. Matar cedo
Critérios escritos no BRIEF antes de construir. Matar ou pivotar quando: a procura não se confirma no prazo, um crítico encontra risco existencial, o custo mensal previsto supera o orçamento definido pelo utilizador, a manutenção prevista é alta, ou o MVP exige sistemas muito além da cunha. Apostas mortas ficam no PORTFOLIO com uma linha sobre o que se aprendeu.

## 6. Autonomia
- Avançar sem perguntar em tudo o que é reversível: pesquisa, análise, código, testes, builds locais, rascunhos, assets.
- Uma única ronda de perguntas no arranque, só se faltar algo que muda a escolha (orçamento máximo mensal, tempo semanal, nichos proibidos); caso contrário assumir: orçamento ~0 € até haver tração, solo, web primeiro, e dizer o que se assumiu.
- Quando uma ferramenta não existe na sessão (emulador, Editor Unity, conta de serviço, instância n8n), preparar o resto e indicar o passo do utilizador — sem fingir que foi feito.
- Em sessões longas ou agendadas: avançar uma porta de cada vez, atualizar `progress.md` e o PORTFOLIO, e deixar as aprovações pendentes num só pacote.

## 7. Relatório de cada sessão
PORTFOLIO atualizado (tabela), aposta(s) em curso e porta atual, evidência nova (com etiquetas), o que foi construído e testado (com resultados), riscos, **pacote de aprovações pendentes**, e a próxima ação.