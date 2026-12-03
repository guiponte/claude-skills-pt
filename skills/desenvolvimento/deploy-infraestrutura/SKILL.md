---
name: "deploy-infraestrutura"
description: "Usar para pôr apps, sites, APIs, bots ou servidores de jogo em produção e mantê-los: escolher alojamento, Docker, CI/CD, variáveis e segredos, bases de dados, domínios, HTTPS, monitorização, backups e rollback."
---

# Deploy e infraestrutura

Inspirado em garrytan/gstack (setup-deploy, land-and-deploy, canary; MIT, (c) 2026 Garry Tan) e iamzifei/show-me-the-money (money-ops, modo canary; CC BY-NC 4.0, uso próprio). Reescrito de forma independente do fornecedor.

**Aprovação humana obrigatória** antes de: criar recursos pagos ou subir de plano, comprar domínios, fazer deploy para produção, correr migrações em produção, apagar recursos ou dados. Mostra o custo mensal estimado (confirmado na página de preços atual) e se a ação é reversível.

## 1. Escolher onde alojar (o mais simples que serve)
| Caso | Opção típica |
|---|---|
| Site estático, landing, site de restaurante, jogo HTML5 | Cloudflare Pages, GitHub Pages, Netlify, Vercel (tier grátis) |
| Frontend + funções leves | Vercel/Netlify/Cloudflare Workers |
| API/backend com estado, bots, workers, cron | Railway, Render, Fly.io, ou um VPS pequeno com Docker |
| Base de dados gerida | Postgres gerido (Neon, Supabase, Railway) ou SQLite com backups para coisas pequenas |
| Ficheiros/fotos | Armazenamento de objetos (Cloudflare R2, S3, Backblaze B2) |
| Self-hosted em casa (NAS, arquivo de fotos) | Docker Compose + reverse proxy (Caddy) + Tailscale/WireGuard em vez de abrir portas |
| Servidor de jogo dedicado | VPS perto dos jogadores; para co-op pequeno, preferir host-cliente/relay do serviço de rede do motor |
| Bots de automação/trading 24/7 | VPS ou PaaS com reinício automático, logs e alertas |
Critérios: custo com o tráfego real, escalar a zero, região (UE para dados de clientes portugueses, por causa do RGPD), facilidade de rollback. Confirma preços e tiers gratuitos atuais antes de recomendar.

## 2. Preparar a app
- **Configuração por variáveis de ambiente**. `.env.example` no repositório; `.env` real no `.gitignore`.
- **Segredos** só no gestor de segredos da plataforma/CI. Nunca no código, no frontend nem em logs. Chaves com permissões mínimas.
- **Dockerfile** multi-stage, imagem pequena, utilizador não-root, `HEALTHCHECK`; `docker compose` para desenvolvimento local igual à produção.
- **Endpoint de saúde** (`/health`) que verifica dependências críticas.
- **Migrações de BD** versionadas e compatíveis com a versão anterior (expandir → migrar → contrair), para o rollback não partir nada.
- **Logs** estruturados (JSON) para stdout.

## 3. CI/CD (GitHub Actions como base)
Pipeline: instalar → lint/tipos → testes → build → scan de dependências → deploy para **staging/preview** automático → **produção** só com aprovação (environment protegido ou passo manual).
- Fixar versões de actions; segredos em `secrets`; `permissions:` mínimas.
- Cache de dependências.
- Previews por PR quando a plataforma suporta.
- Jogos: builds Unity em CI (GameCI); upload Steam/itch só com aprovação (skill `publicar-jogo-steam-itch`).

## 4. Domínio e HTTPS
DNS (Cloudflare recomendado), registos A/AAAA/CNAME, HTTPS automático (plataforma ou Caddy/Let's Encrypt), redirecionar `http→https` e `www`↔raiz, cabeçalhos de segurança (HSTS, CSP básica, `X-Content-Type-Options`). Email do domínio: SPF, DKIM, DMARC.

## 5. Deploy seguro
1. **Baseline** antes: tempo de resposta, taxa de erros, conversão (se houver).
2. Deploy para staging → testes de fumo (skill `qa-webapp-playwright`).
3. **Aprovação** → produção.
4. **Canary** nas horas seguintes: comparar com a baseline, procurar tipos de erro novos, verificar fluxos críticos (login, pagamento, reserva).
5. **Rollback** pronto e testado: versão anterior com um comando. Degradação forte em duas verificações seguidas → alertar e recomendar rollback.

## 6. Operar
- **Disponibilidade** (UptimeRobot, Better Stack ou cron com alerta) no `/health`.
- **Erros** (Sentry ou equivalente), métricas básicas, alertas por email/Telegram.
- **Backups** automáticos da BD e dos ficheiros, fora do servidor, com **teste de restauro** periódico. Regra 3-2-1 para fotos e dados pessoais.
- **Atualizações**: dependências e imagens base (Dependabot/Renovate), patches de SO no VPS, firewall só com as portas necessárias, SSH só com chave.
- **Custos**: alertas de orçamento; rever mensalmente (skill `desempenho-e-custos`).
- **Runbook** curto no repositório: deploy, rollback, restaurar backup, rodar segredos.

## 7. Verificar antes de dizer "está no ar"
URL público com HTTPS válido; `/health` OK; fluxo principal testado no ambiente real; logs sem erros novos; backup configurado; rollback documentado. Evidência para cada ponto.

## Saída
Arquitetura escolhida (e porquê), custo mensal estimado, ficheiros criados (Dockerfile, workflow de CI, `.env.example`, runbook), passos que dependem do utilizador (contas, pagamentos, DNS) e checklist de verificação.