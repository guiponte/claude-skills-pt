---
name: "publicar-jogo-steam-itch"
description: "Usar para publicar ou atualizar um jogo na Steam (Steamworks, SteamPipe, depots, branches beta, revisão) ou no itch.io (butler, canais, HTML5), incluindo checklists antes do lançamento."
---

# Publicar jogos na Steam e no itch.io

Adaptado de gamedev-skills/awesome-gamedev-agent-skills (steam-publish, itch-publish; Apache 2.0; verificado pelos autores em 2026-11-11). Condensado. Sem os scripts verificadores: os ficheiros `.vdf` são revistos à mão. O upload corre no PC da pessoa (steamcmd/butler); o Claude escreve e revisa os scripts e os comandos.

**Taxas, tempos de espera, tempos de revisão e limites mudam:** confirma sempre na documentação oficial do Steamworks e do itch.io antes de dar datas.

**Fora do âmbito:** integração do SDK no código (conquistas, lobbies, Cloud) → Steamworks.NET ou Facepunch.Steamworks no Unity; estratégia de preço → skill `precos-e-monetizacao`; marketing → `lancamento-e-crescimento`.

## Steam

### Configuração única (feita pela pessoa)
1. Conta de parceiro Steamworks (identidade, banco, impostos) e taxa Steam Direct por jogo → obtém o **App ID**. Pagar cedo: verificação fiscal e período de espera contam em tempo de calendário.
2. **Conta de build dedicada** no grupo de parceiro, só com *Edit App Metadata* e *Publish App Changes To Steam*. Para pôr um build vivo em `default` depois do lançamento precisa do Steam Guard móvel.
3. Steamworks SDK no PC de upload; só se usa `tools/ContentBuilder/` (`builder*/` steamcmd, `content/` ficheiros do jogo, `scripts/` .vdf, `output/` logs).
4. **Nunca** pôr no repositório a password nem o `config.vdf` do steamcmd.

### Fluxo
1. **App Admin** (pessoa): opções de lançamento por SO (exe sem `/` nem `.` no início; no macOS apontar para `Game.app`); depots ("Base Content", "Windows Content"); adicionar **todos os depots** ao pacote *Developer Comp* e ao pacote da loja; **Publicar** a configuração (configuração não publicada é a falha de upload mais comum).
2. **Página da loja** (pessoa): assets, descrição, tags, trailer, requisitos, **Content Survey** (incluindo IA generativa) → "Mark as ready for review". Depois de aprovada, clicar **Post as Coming Soon**; o período mínimo de "Em breve" só conta com a página pública.
3. **Script de build** (`scripts/app_build_<AppID>.vdf`):
```
"AppBuild"
{
    "AppID"       "1000"
    "Desc"        "1.0.0 launch build"
    "ContentRoot" "..\content\"
    "BuildOutput" "..\output\"
    "Preview"     "1"
    "Depots"
    {
        "1001" { "FileMapping" { "LocalPath" "*" "DepotPath" "." "recursive" "1" } }
    }
}
```
Vários SOs/depots → um `depot_build_<DepotID>.vdf` por depot. Excluir símbolos e ficheiros de debug (`FileExclusion "*.pdb"`).
4. **Primeira corrida com `"Preview" "1"`** (só gera logs e manifest). Ler o log.
5. **Upload** sem `Preview`: `steamcmd +login <conta_build> +run_app_build <caminho>\app_build_1000.vdf +quit`.
6. **Pôr vivo numa branch beta primeiro** (`"SetLive" "beta"` ou no site, com password na branch). A pessoa instala e confirma que arranca em todos os SOs anunciados. Promover para `default` à mão (não dá por script).
7. **Revisão do build**: só depois de submeter a página; revisto o build em `default`, quase final, a arrancar em todos os SOs e com todas as funcionalidades marcadas na página (desmarcar o que não está feito, ex.: "Online co-op" se ainda só há local).
8. **Lançar**: nada se lança sozinho — a pessoa clica *Release App* → *Publish Now* → *Release Now*.
9. **Atualizações**: upload → beta → testar → promover a `default`.

### Erros comuns
- "Failed to get application info" → App ID errado, conta sem acesso, ou configuração não publicada.
- `status = 6` → conta sem permissão ou `ContentRoot`/`LocalPath` a apontar para pasta vazia.
- Mac/Linux instala sem ficheiros → depot fora do pacote.
- Mudar email/telefone da conta de build perto do lançamento bloqueia-a durante dias.
- Steam Deck "Unknown" é uma revisão à parte e não bloqueia o lançamento.
- Unity: nunca enviar um Development build; usar LZ4 (não LZ4HC) para patches pequenos; incluir `steam_appid.txt` só para testes locais.

## itch.io (butler)
1. A pessoa cria a página em `itch.io/game/new`: *Downloadable* para builds nativos ou *HTML* para browser; manter **Draft** até estar pronta (só entra em "Most Recent" na primeira publicação pública).
2. Alvo `<utilizador>/<jogo>` = endereço da página em minúsculas.
3. Instalar butler (itchio.itch.io/butler); `butler login` (abre o browser, feito pela pessoa); em CI, `BUTLER_API_KEY` num segredo.
4. Pasta portátil com só o que o jogador corre. **Nunca** instaladores nem arquivos já comprimidos (estragam os patches).
5. Verificar antes: `butler push <pasta> <user>/<jogo>:<canal> --dry-run` (sem login) e `butler validate <pasta>`.
6. Publicar: `butler push ./build/windows user/jogo:windows --userversion 1.2.0` (um canal por plataforma: `windows`, `osx`, `linux`, `html`, `android`). Nomes de canal fixos para sempre.
7. A pessoa termina a página: tags de plataforma corretas, "played in the browser" no canal HTML, divulgação de IA, classificação de conteúdo.
8. HTML5: `index.html` na raiz; limites aproximados de 1000 ficheiros, 500 MB no total e 200 MB por ficheiro (confirmar).
9. Atualizar: `butler push-preview` para ver o que muda, depois `push` para o mesmo canal; `butler status user/jogo` para confirmar.

## Checklist antes do lançamento
- Build release (não debug), testado limpo noutro PC, em todos os SOs anunciados.
- Save/load, definições (resolução, áudio, controlos), comando, fecho limpo.
- Co-op: testado com o número máximo de jogadores e com alguém a sair a meio.
- Créditos e licenças de assets/fontes/música de terceiros.
- Página da loja coerente com o que o build faz.

## Relatório
O que foi preparado (scripts, comandos), o que a pessoa tem de fazer no site e por que ordem, e os IDs ou confirmações que são precisos dela.