---
name: "backend-bases-dados"
description: "Usar para desenhar e construir backends e bases de dados de apps, jogos e sites: esquema e migrações Postgres/SQLite, índices, RLS, APIs REST, autenticação, filas, webhooks, Supabase e testes de backend."
---

# Backend e bases de dados

Adaptado em parte de supabase/agent-skills (supabase-postgres-best-practices, supabase; MIT, (c) 2026 Supabase), condensado e traduzido. As regras de Postgres valem para Postgres em qualquer lado. Consultas analíticas pontuais ficam com o plugin `data` da Anthropic, se estiver instalado (sql-queries); deploy e operação com `deploy-infraestrutura`; revisão de segurança com `revisao-codigo-seguranca`.

## 1. Escolher a stack (o mais simples que serve)
- **Postgres** por omissão (gerido: Supabase, Neon, Railway). **SQLite** para apps locais, protótipos e ferramentas de um só utilizador.
- **Supabase** quando dá jeito ter auth, storage, realtime e APIs prontas; mas a segurança passa a depender de RLS bem feita.
- Backend próprio: Node (Fastify/Hono/NestJS) ou Python (FastAPI) com ORM/query builder tipado (Prisma, Drizzle, SQLAlchemy). Segue o que o projeto já usa.
- Jogos: Roblox → DataStores (`especialista-jogos`); Unity online → backend do serviço de rede escolhido ou API própria só para o que precisa de autoridade (contas, economia, leaderboards).

## 2. Esquema (o modelo de dados segue as queries)
- Lista primeiro as queries e as regras de integridade; o esquema serve-as. Campos consultados, filtrados ou atualizados sozinhos → colunas próprias; JSONB só para documentos lidos inteiros ou atributos realmente variáveis.
- Chaves primárias `bigint generated always as identity` (ou UUIDv7 se precisas de IDs gerados fora da BD); nomes em minúsculas com `_`.
- Tipos certos: `timestamptz` (nunca `timestamp` sem fuso), `numeric` para dinheiro (ou inteiros em cêntimos), `text` + `check` em vez de `varchar(n)` arbitrário, enums com cuidado (difíceis de alterar).
- Integridade na BD: `not null`, `unique`, `check`, chaves estrangeiras **com índice** na coluna que referencia.
- `created_at`/`updated_at` em tudo; *soft delete* só quando há razão (e lembra-te do RGPD: apagar tem de apagar — ver `privacidade-rgpd`).

## 3. Migrações
- Versionadas no repositório, uma mudança lógica por migração, testadas numa cópia antes de produção.
- Compatíveis com a versão anterior da app: **expandir → migrar dados → contrair** (nunca renomear/apagar coluna em uso num só passo).
- Tabelas grandes: `create index concurrently`, adicionar colunas sem default volátil, backfill em lotes.
- **Migrações em produção e qualquer coisa que apague dados exigem aprovação humana e backup verificado.**

## 4. Desempenho
- Índices para os `WHERE`, `JOIN` e `ORDER BY` reais; compostos pela ordem igualdade → intervalo; parciais para subconjuntos (`where deleted_at is null`); GIN para JSONB e texto completo.
- Confirmar com `EXPLAIN (ANALYZE, BUFFERS)` e `pg_stat_statements`; nada de índices "por precaução" (custam nas escritas).
- N+1 → joins ou carregamento em lote; paginação por cursor (`where id > $ultimo order by id limit n`), não `offset` grande.
- Inserções em lote; `insert ... on conflict do update` para upserts.
- Ligações: pooler (PgBouncer/Supavisor) em serverless; transações curtas; timeouts de statement e de inatividade.
- Filas na BD: `select ... for update skip locked`; tarefas periódicas com `pg_cron` ou o scheduler da plataforma.
- Pesquisa semântica: `pgvector` com índice HNSW (ver `ia-em-produtos`).

## 5. Segurança de dados
- Privilégio mínimo: a app não liga como superuser; papéis separados para migrações e runtime.
- **Supabase/RLS**: RLS ligada em todas as tabelas expostas; políticas por operação usando `(select auth.uid())` (avaliado uma vez); índice nas colunas usadas nas políticas; a chave `service_role` nunca vai para o cliente; **testar as políticas** com utilizadores diferentes (o utilizador A não vê dados do B).
- Queries sempre parametrizadas; validar inputs na fronteira (Zod/Pydantic).
- Segredos fora do código (`deploy-infraestrutura`).

## 6. APIs
- REST com recursos no plural, códigos HTTP corretos, erros num formato único (`{error: {code, message}}`), paginação por cursor, filtros explícitos, versão no caminho (`/v1`) quando há clientes externos.
- Contrato escrito (OpenAPI) gerado do código ou o código gerado dele; tipos partilhados com o frontend.
- **Idempotência** em operações que mexem em dinheiro ou stock (`Idempotency-Key`), limites de pedidos (rate limiting), timeouts e retries com backoff nas chamadas a terceiros.
- Autenticação: usar um fornecedor ou biblioteca testada (Supabase Auth, Auth.js, Clerk, Lucia-like), nunca criptografia caseira; sessões com cookies `HttpOnly; Secure; SameSite`, ou JWT de curta duração com refresh; autorização verificada em cada endpoint (dono do recurso).
- Webhooks recebidos: verificar assinatura, responder rápido (2xx) e processar em fila, deduplicar pelo ID do evento. Detalhes em `automacao-workflows`.
- Trabalho lento (emails, imagens, IA) fora do pedido: filas/jobs.

## 7. Testes do backend
- Testes de integração contra uma BD real descartável (Docker/Testcontainers ou Supabase local), com migrações aplicadas; seeds mínimos por teste.
- Testar: regras de negócio, autorização (acesso negado a dados alheios), casos limite, idempotência, concorrência em operações críticas.
- Contrato da API verificado (schema de resposta).

## Saída
Esquema (SQL ou ORM) com explicação curta das escolhas, migrações, endpoints com validação, políticas de acesso, testes e o que ficou por decidir. Assinala as ações que precisam da aprovação do utilizador (produção, dados reais, custos).