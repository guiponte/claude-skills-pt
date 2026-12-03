---
name: "audio-sound-design"
description: "Usar para criar, tratar e integrar som em jogos, apps e vídeos: efeitos sonoros procedurais, processamento com ffmpeg (loudness, cortes, loops, formatos), variação, mixagem por buses, música adaptativa e licenças de áudio."
---

# Áudio e sound design

Método de mixagem baseado na disciplina audio-design de gamedev-skills/awesome-gamedev-agent-skills (Apache 2.0), adaptado a Unity, Roblox e web, com a produção de ficheiros acrescentada nesta skill.

## O que é possível
Verifica primeiro o que o teu ambiente tem (na app Claude, a sandbox de código; no Claude Code, o teu computador) — o que se segue foi verificado na sandbox da app Claude.
- Na sandbox existem **Python (numpy, scipy)** e **ffmpeg** (com Vorbis, Opus e MP3): dá para **gerar efeitos sonoros procedurais** (síntese estilo sfxr: moedas, saltos, lasers, explosões, cliques de UI, ruídos) e **processar** ficheiros (cortar, fades, normalizar, converter, fazer loops, medir loudness).
- **Não é possível ouvir** aqui: a verificação é por medição (pico, loudness, duração, espectro) e o utilizador ouve e aprova. Para algo que soe bem à primeira, gerar 3–5 variantes e deixar escolher.
- **Não é composição musical de qualidade comercial nem gravação de voz.** Música: bibliotecas licenciadas, compositores, ou ferramentas de geração externas (verificar a licença e declarar o uso de IA nas lojas). Vozes: atores ou TTS com licença comercial.

## 1. Plano de som
Lista de eventos que precisam de som (do jogo/app), prioridade, estilo (8-bit, cartoon, realista), e o que é música, ambiência, efeitos, UI e voz. Cada evento importante de gameplay tem som **e** sinal visual (acessibilidade).

## 2. Gerar efeitos procedurais (Python)
Osciladores (seno, quadrada, dente de serra, ruído) + envelope ADSR + varrimento de frequência + filtros (scipy) + distorção leve; 44,1 kHz, mono para efeitos; escrever WAV de 16 bits. Receitas: moeda (dois tons a subir, curto), salto (varrimento ascendente), dano (ruído + tom descendente), explosão (ruído filtrado com decaimento longo), clique de UI (transiente muito curto). Gerar com seed para reproduzir e com parâmetros expostos para afinar.

## 3. Processar com ffmpeg
- Cortar silêncio: `silenceremove`; fades: `afade=t=in:d=0.01,afade=t=out:st=X:d=0.05` (evita cliques).
- **Efeitos curtos (< 1 s)**: normalizar por **pico** (ex.: −3 dBFS) — a medição de loudness integrada (LUFS) não funciona bem em sons tão curtos (verificado: devolve valores sem sentido).
- **Música, ambiências, vozes e vídeos**: normalizar por loudness com `loudnorm` (dois passos para precisão); referências comuns: ~−16 LUFS para mobile/web, ~−23 a −18 LUFS para PC/consola, vídeos para redes ~−14 LUFS; pico verdadeiro ≤ −1 dBTP. Medir com `ebur128`.
- Formatos: Unity aceita WAV/OGG (definir compressão no import: ADPCM para efeitos curtos, Vorbis para música em streaming); web: Opus/OGG com fallback AAC/MP3 para Safari antigo; Roblox: OGG ou MP3 carregados como assets (limites de duração/tamanho e regras de moderação da plataforma — confirmar).
- Loops: cortar em passagens por zero, crossfade entre o fim e o início, verificar que o primeiro e o último valores coincidem.

## 4. Integrar (mixagem)
- **Buses/grupos**: Master ← Música (← MusicDuck), Efeitos, Ambiência, UI, Voz. Controlar grupos, não clips soltos. Unity: AudioMixer com grupos e parâmetros expostos; Roblox: SoundGroups; web: Web Audio API (GainNode por bus) ou Howler.js.
- **Sliders de volume**: elevar o valor 0..1 ao quadrado e converter para dB (`20·log10`), com mute em 0 — um slider linear coloca quase toda a mudança no fundo.
- **Ducking**: baixar a música sob vozes e grandes impactos (compressor com sidechain ou tween do bus MusicDuck), sem tocar no volume escolhido pelo jogador.
- **Variação**: pools de 3–5 versões por som repetido, pitch ±5–10% e volume ±1–2 dB, sem repetir a mesma versão seguida; limitar instâncias simultâneas do mesmo som.
- **Espacialização** em 3D: rolloff configurado, prioridade para sons importantes.
- **Música adaptativa**: camadas verticais por intensidade (ligar/desligar em fade) e segmentos horizontais trocados no fim do compasso; eventos sincronizados com a batida usam o tempo de reprodução do áudio, não o tempo de frame.
- Medir uma sessão de 2–5 minutos gravada e ajustar; depois o utilizador ouve.
- Web: o áudio só começa depois de uma interação do utilizador (políticas de autoplay).

## 5. Licenças
Só sons com licença compatível com uso comercial (CC0 ideal: Kenney, Freesound filtrado por licença, bibliotecas pagas com licença). Registar origem, autor e licença em `CREDITS.md`; atribuição nos créditos quando exigida. Música protegida nunca entra (nem em vídeos para redes sem a licença certa). Compras de bibliotecas = aprovação.

## Saída
Ficheiros de áudio prontos (formato, pico/loudness medidos, duração), script de geração com parâmetros, configuração de buses/mixer, código de integração, `CREDITS.md`, e a lista do que o utilizador deve ouvir e aprovar.