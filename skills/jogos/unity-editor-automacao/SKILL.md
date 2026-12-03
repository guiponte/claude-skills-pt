---
name: "unity-editor-automacao"
description: "Usar para criar ferramentas e automações do Editor Unity 6: menus, janelas, inspectors, processamento automático de assets, operações em lote em cenas e prefabs, validações, testes e builds em linha de comando e CI."
---

# Automação do Editor Unity 6

Complementa `unity6-gamedev` (código de jogo). Aqui trata-se de **código que corre no Editor** para poupar trabalho manual. Confirma sempre a versão em `ProjectSettings/ProjectVersion.txt` antes de usar APIs.

## Regras base
- Scripts de editor numa pasta `Editor/` ou num assembly `.asmdef` com plataforma só Editor; nunca `using UnityEditor` em código de runtime sem `#if UNITY_EDITOR`.
- **Tudo o que mexe em objetos passa pelo Undo**: `Undo.RecordObject`, `Undo.RegisterCreatedObjectUndo`, `Undo.DestroyObjectImmediate`. Agrupar com `Undo.IncrementCurrentGroup` + `Undo.SetCurrentGroupName`.
- Editar dados serializados com `SerializedObject`/`SerializedProperty` (respeita prefabs, overrides e Undo) ou, com acesso direto, chamar `EditorUtility.SetDirty` e `PrefabUtility.RecordPrefabInstancePropertyModifications`.
- Operações em lote em assets dentro de `AssetDatabase.StartAssetEditing()` / `StopAssetEditing()` (em `try/finally`), depois `AssetDatabase.SaveAssets()`.
- Mostrar progresso em tarefas longas: `EditorUtility.DisplayCancelableProgressBar` + `ClearProgressBar` no `finally`.
- Ferramentas destrutivas (apagar, substituir em massa) pedem confirmação com `EditorUtility.DisplayDialog` e têm modo "dry run" que só lista o que mudaria.

## Pontos de extensão
| Objetivo | API |
|---|---|
| Comando no menu / atalho | `[MenuItem("Tools/Projeto/Fazer X %#x")]`, `[MenuItem(..., true)]` para validação |
| Menu de contexto de componente | `[MenuItem("CONTEXT/Rigidbody/...")]`, `[ContextMenu]` |
| Janela de ferramenta | `EditorWindow` com `CreateGUI()` (UI Toolkit) |
| Inspector personalizado | `[CustomEditor(typeof(T))]` + `CreateInspectorGUI()`; `[CustomPropertyDrawer]` para tipos |
| Correr ao abrir/recompilar | `[InitializeOnLoad]` / `[InitializeOnLoadMethod]`; trabalho pesado em `EditorApplication.delayCall` |
| Reagir a import de assets | `AssetPostprocessor` (`OnPreprocessTexture`, `OnPreprocessModel`, `OnPreprocessAudio`, `OnPostprocessAllAssets`) |
| Formato de ficheiro próprio | `ScriptedImporter` |
| Configurações padrão por tipo | Presets e Preset Manager |
| Gizmos e handles na cena | `OnDrawGizmos`, `Handles` em `OnSceneGUI` |
| Antes/depois do build | `IPreprocessBuildWithReport` / `IPostprocessBuildWithReport` |
| Entrar/sair de Play | `EditorApplication.playModeStateChanged` |

## Automações úteis (padrões)
- **Import automático**: texturas em `UI/` como Sprite sem mipmaps; modelos com escala e materiais certos; áudio curto como ADPCM e música como Vorbis em streaming (ligar com `desempenho-e-custos`).
- **Validação do projeto** (menu + antes do build): referências em falta (`SerializedProperty` com `objectReferenceInstanceIDValue != 0` mas valor nulo), scripts em falta (`GameObjectUtility.GetMonoBehavioursWithMissingScriptCount`), cenas fora da lista de build, texturas sem compressão, nomes fora da convenção, layers/tags errados. Relatório clicável (`EditorGUIUtility.PingObject`).
- **Operações em lote em cenas**: `EditorSceneManager.OpenScene(path, OpenSceneMode.Single)` → alterar → `MarkSceneDirty` → `SaveScene`, cena a cena (pedir para guardar a cena atual antes: `SaveCurrentModifiedScenesIfUserWantsTo`).
- **Prefabs**: `PrefabUtility.LoadPrefabContents` → alterar → `SaveAsPrefabAsset` → `UnloadPrefabContents`; nunca editar instâncias quando a mudança é no prefab.
- **Geração de conteúdo**: ScriptableObjects a partir de CSV/JSON (ex.: tabela de economia vinda de `game-design-economia`), atlas, níveis a partir de dados, colocar objetos por regras (ligar com `mundos-procedurais-abertos`).
- **Atalhos de fluxo**: abrir a cena de arranque e entrar em Play, capturas de ecrã em várias resoluções, incrementar versão antes do build.

## Linha de comando e CI
- Executar um método estático: `Unity -batchmode -nographics -quit -projectPath <proj> -executeMethod Ferramentas.Build.Release -logFile build.log` e verificar o código de saída. Em `-batchmode`, sem diálogos nem janelas; terminar com `EditorApplication.Exit(código)` quando o método é assíncrono.
- Testes: `Unity -batchmode -projectPath <proj> -runTests -testPlatform EditMode -testResults results.xml` (repetir com `PlayMode`); não usar `-quit` com `-runTests`.
- Builds por script com `BuildPipeline.BuildPlayer` ou com o Build Profile ativo; verificar `BuildReport.summary.result` (ver `unity6-gamedev`).
- CI: GameCI (GitHub Actions) com licença guardada em segredos; cache da pasta `Library/`.
- Argumentos próprios lidos de `System.Environment.GetCommandLineArgs()`.

## Verificar
- Compila sem erros no Editor e em batchmode.
- Testes EditMode para a lógica das ferramentas (ex.: o validador encontra os casos plantados num projeto de teste).
- Undo funciona (Ctrl+Z desfaz a operação inteira num passo).
- Correr em modo "dry run" primeiro num projeto real e rever a lista.
- Sem acesso ao Editor (por exemplo, na app Claude): entregar os scripts completos com o caminho exato e pedir à pessoa que corra o menu ou o comando e cole a consola.

## Armadilhas
- Esquecer `SetDirty`/Undo → mudanças perdidas ao fechar.
- `AssetPostprocessor` que altera o próprio asset sem condição → reimport em ciclo.
- `[InitializeOnLoad]` pesado → cada recompilação fica lenta.
- Editar cenas/prefabs com `FindObjectsByType` enquanto outra cena está aberta → mudanças no sítio errado.
- `AssetDatabase.Refresh()` dentro de ciclos.