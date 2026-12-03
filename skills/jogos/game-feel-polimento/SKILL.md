---
name: "game-feel-polimento"
description: "Usar quando uma mecânica de jogo funciona mas parece fraca: screen shake, hit-stop, easing, squash and stretch, partículas, som, flashes e números, com níveis de intensidade e opções de acessibilidade (Unity, Roblox, web)."
---

# Game feel e polimento

Adaptado de gamedev-skills/awesome-gamedev-agent-skills (game-feel; Apache 2.0). Os exemplos originais em Godot foram reescritos aqui para Unity, Roblox e web.

**Princípio:** o feedback vende a ação — várias respostas pequenas, breves e exageradas disparadas juntas num evento. Esta camada **nunca muda a simulação**: o shake move a câmara (não o corpo) e o hit-stop escala o tempo (não pára a lógica).

## Fluxo
1. **Eventos discretos**: o feedback liga-se a eventos (`hit`, `landed`, `picked_up`, `died`, `delivered`). Se a mecânica não os emite, acrescenta eventos C#/BindableEvents/emitters; nunca polling.
2. **Nível por evento**, disparado por uma só função `Feedback(nivel, posicao)` para manter proporção no jogo todo.
3. **Começa com 2–3 canais** (som, partículas, shake), joga, e acrescenta até o evento "ler". Hit-stop e shake são os mais fortes e mais abusados: só para impactos.
4. **Easing em tudo o que se move**: overshoot (back) para "pops", ease-out para assentar, ease-in só para antecipação.
5. **O que corre durante o hit-stop**: o decaimento do shake e as animações de UI usam tempo real; a pose congelada não.
6. **Acessibilidade**: intensidade do shake 0–100%, reduzir flashes, reduzir movimento de câmara.
7. **Verificar**: teste automático (dois eventos com 30 ms de diferença → time scale volta a 1,0 depois do hit-stop mais longo; trauma chega a 0 em `1/decay` s; escalas voltam exatamente ao valor de repouso), depois pedir à pessoa que jogue: o impacto lê-se? algo enjoa? o input continua a responder?

## Níveis
| Nível | Trauma | Hit-stop | Partículas | Extra | Exemplos |
|---|---|---|---|---|---|
| pequeno | 0,10–0,20 | nenhum | 0–4 | som curto | passo, moeda, hover na UI |
| médio | 0,30–0,50 | 0,04–0,06 s | 6–12 | flash | golpe normal, aterrar, apanhar |
| grande | 0,70–1,00 | 0,10–0,15 s | 20–40 | flash, zoom, número | crítico, boss, morte, explosão, entrega perfeita |

## Screen shake por trauma
Shake = trauma² (golpes leves quase não mexem, fortes batem). Os golpes **somam** trauma (máx. 1), que decai em tempo real. Usa ruído ou senos somados em frequências não relacionadas, nunca aleatório por frame (parece estática).
- **Unity**: Cinemachine — `CinemachineBasicMultiChannelPerlin` com `AmplitudeGain` = `trauma*trauma*forca`, decaimento com `Time.unscaledDeltaTime`; para impactos pontuais `CinemachineImpulseSource` + `CinemachineImpulseListener`.
- **Roblox**: offset em `Humanoid.CameraOffset` ou CFrame da câmara em `RenderStepped` (só no cliente), com senos e decaimento.
- **Web**: offset do container da câmara (Phaser `cameras.main.shake` para casos simples; three.js offset da câmara num pivô).

## Hit-stop que aguenta golpes sobrepostos
Abranda o tempo e repõe depois de um atraso em **tempo real**; só a chamada mais recente repõe (contador/ID).
```csharp
// Unity
int _id;
public void HitStop(float dur = 0.08f, float slow = 0.05f) => StartCoroutine(Do(++_id, dur, slow));
IEnumerator Do(int id, float dur, float slow) {
    Time.timeScale = slow;
    yield return new WaitForSecondsRealtime(dur);
    if (id == _id) Time.timeScale = 1f;
}
```
Em multiplayer (Roblox, co-op online) não se pode abrandar o tempo global: congela só a animação/visual local do atacante e do alvo.

## Outros canais
- **Squash & stretch**: escala visual (não o collider) ao saltar/aterrar, preservando o volume aproximado (x·y ≈ 1); volta ao repouso com ease-out.
- **Flash branco** 1–2 frames no alvo atingido; knockback curto.
- **Partículas** com direção do impacto; poucas e rápidas.
- **Som** com variação de pitch (±5–10%) para não repetir; camadas (impacto + corpo + cauda).
- **Números/pop-ups** a subir com overshoot e a desaparecer.
- **Zoom/FOV** curto em eventos grandes.
- **Controlos**: coyote time (~0,1 s), buffer de input (~0,1 s), salto com altura variável; vibração do comando proporcional ao nível.

## Armadilhas
- Shake no corpo em vez da câmara → dessincroniza colisões e mira.
- Hit-stop em tudo → o jogo parece a encravar.
- Todos os eventos ao mesmo nível → nada se destaca.
- Tweens que não voltam exatamente ao repouso → escalas a derivar ao longo do tempo.
- Polimento antes de a mecânica ser divertida → usa primeiro `prototipo-rapido`, se existir.