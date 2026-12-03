---
name: "git-gestao-projetos"
description: "Usar para organizar o trabalho de código e de projeto: Git (branches, commits, merges, conflitos, tags e versões), GitHub (issues, PRs, Actions, releases), changelog, e planeamento em tarefas, marcos e checkpoints."
---

# Git e gestão de projetos

Inspirado em obra/superpowers (finishing-a-development-branch, using-git-worktrees; MIT, (c) 2025 Jesse Vincent) e callstackincubator/agent-skills (github-actions; MIT, (c) 2026 Callstack Incubator), adaptado e alargado. CI/CD de deploy fica com `deploy-infraestrutura`; revisão de código com `revisao-codigo-seguranca`.

**Aprovação humana obrigatória**: `push` para repositórios remotos, abrir/fazer merge de PRs, criar releases e tags públicas, `push --force`, reescrever histórico partilhado, apagar branches remotas, mudar visibilidade ou permissões do repositório. Trabalho local (branches, commits, stash, worktrees) avança sem perguntar.

## 1. Git no dia a dia
- Ler o estado antes de agir: `git status`, `git branch`, `git log --oneline -10`.
- Nunca trabalhar diretamente em `main`: branch por tarefa (`feat/inventario`, `fix/crash-save`, `chore/deps`).
- Commits pequenos e com um propósito, mensagens no formato **Conventional Commits** (`feat:`, `fix:`, `refactor:`, `test:`, `docs:`, `chore:`; `!` para quebra de compatibilidade). Corpo explica o porquê.
- `.gitignore` certo desde o início (`node_modules/`, `.env`, `Library/` e `Temp/` no Unity, builds); **nunca** commitar segredos — se acontecer, rodar o segredo (apagá-lo do histórico não chega).
- Ficheiros grandes (texturas, modelos, áudio em jogos): Git LFS configurado antes de os adicionar; Unity com `.gitattributes` e Smart Merge (UnityYAMLMerge) para cenas e prefabs.
- Trabalho paralelo isolado: `git worktree add ../projeto-feat feat/x`.
- Conflitos: perceber as duas intenções antes de escolher; correr os testes depois de resolver; em cenas/prefabs Unity, preferir evitar (uma pessoa por cena) a resolver à mão.
- Desfazer em segurança: `git restore`, `git revert` (histórico partilhado), `git reset` só em commits locais; `git reflog` para recuperar.

## 2. Terminar uma branch
1. Testes e verificação passam (evidência, não "deve passar").
2. Atualizar com a base (`rebase` local ou `merge`) e voltar a testar.
3. Rever o diff completo (`git diff main...HEAD`) contra o objetivo.
4. Escolher com o utilizador: merge local / abrir PR / manter a branch / descartar (descartar é irreversível → confirmar).
5. Limpar worktrees e branches locais já integradas.

## 3. GitHub
- **Issues** com contexto, critérios de aceitação e etiquetas (`bug`, `feature`, `prioridade:alta`); templates de issue e PR no repositório.
- **PRs** pequenos com descrição (o quê, porquê, como testar, capturas), ligados à issue (`Closes #12`), CI verde antes de pedir merge.
- **Actions**: workflow de CI (instalar → lint → testes → build) em cada PR; versões de actions fixadas; `permissions` mínimas; segredos em `secrets`; cache de dependências; artefactos de build descarregáveis (ex.: builds de teste de apps/jogos). Builds Unity: GameCI; React Native: builds de simulador/emulador em CI.
- **Proteção de `main`**: exigir PR e CI verde (mudar definições do repositório = aprovação).
- Usar o `gh` CLI ou o conector do GitHub quando disponíveis; sem acesso ao repositório, entregar os comandos e ficheiros para o utilizador aplicar.

## 4. Versões e releases
- **SemVer** (`MAJOR.MINOR.PATCH`); em jogos e apps, versão visível no menu/definições e número de build a subir sempre.
- `CHANGELOG.md` (formato Keep a Changelog) gerado a partir dos commits e revisto à mão para os utilizadores.
- Tag anotada por release; release no GitHub com notas e artefactos (publicar = aprovação).

## 5. Gestão do projeto
- **Marcos** com objetivo verificável e data (ex.: "demo jogável para Next Fest"); cada marco dividido em **tarefas** de ≤ 1 dia com critério de "feito".
- Quadro simples: Backlog → A seguir → Em curso (limite de 2–3) → Revisão → Feito. Para listas de tarefas com donos e datas, usar a ferramenta de tarefas da equipa (GitHub Projects, Trello, Linear...); para projetos no GitHub, Issues + Projects.
- **Checkpoints** (projetos divididos em etapas): cada checkpoint tem objetivo, entregáveis, testes e um `progress.md` atualizado no fim (feito, decisões, próximo passo) — é isso que permite retomar noutra sessão sem reconstruir contexto.
- Revisão semanal: o que saiu, o que bloqueou, o que se corta. Âmbito cresce → cortar antes de adiar a data.
- Decisões técnicas registadas como ADR (`arquitetura-software`).

## Saída
Comandos executados (locais) e o seu resultado, commits criados, estado da branch, PR/release preparado mas por publicar (com o texto), plano de marcos e tarefas, e as ações remotas que esperam aprovação.