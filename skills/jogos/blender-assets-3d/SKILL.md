---
name: "blender-assets-3d"
description: "Usar para criar ou preparar modelos e assets 3D com Blender por código (bpy): modelos low-poly e modulares, materiais PBR, UVs, LODs, colisões, animação simples, renders de pré-visualização e exportação glTF/FBX para Unity, Roblox e web."
---

# Assets 3D com Blender

Pipeline de assets para jogos e web feito com a API Python do Blender (`bpy`). Direção de arte e escolha do caminho de produção também estão na disciplina create-game-assets do pack `especialista-jogos`.

## O que é possível
Verifica primeiro o que o teu ambiente tem (na app Claude, a sandbox de código; no Claude Code, o teu computador) — o que se segue foi verificado na sandbox da app Claude.
- **Na sandbox ou num computador com Python**: `pip install bpy --break-system-packages` instala o Blender como módulo Python (testado com 5.3, sem interface). Dá para gerar geometria, modificadores, materiais, UVs, animações por keyframes, exportar `.glb`/`.gltf`/`.fbx`/`.obj` e renderizar pré-visualizações PNG.
- **Renders são lentos** (sem GPU, renderização por software): usar resoluções pequenas (≤ 640 px) e poucas amostras só para verificar forma e cor; renders finais no PC do utilizador.
- **No PC do utilizador**: com o Blender instalado e acesso ao computador, os scripts podem correr com `blender -b ficheiro.blend --python script.py`; sem isso, entregar o script e o utilizador corre-o (Scripting → Run Script).
- **Não é escultura nem modelação artística orgânica de alta qualidade**: personagens detalhadas, rostos e texturas pintadas à mão estão fora do alcance de código. Para isso: assets licenciados (Kenney, Quaternius, Poly Haven — confirmar licenças), artistas, ou ferramentas próprias. Aqui brilham: props, modulares, arquitetura, low-poly estilizado, procedimentais, kits de níveis, limpeza e conversão de assets existentes.

## Regras de código bpy
- Começar com cena limpa (`bpy.ops.wm.read_factory_settings(use_empty=True)`) ou abrir o `.blend` dado.
- Preferir a API de dados (`bpy.data`, `bmesh`) a operadores (`bpy.ops`), que dependem de contexto e falham em modo sem interface.
- Confirmar `bpy.app.version` e as APIs dessa versão (nomes de inputs do Principled BSDF e do exportador mudam entre versões).
- Unidades em metros; origem no sítio certo (base do objeto para props, centro para rotação); aplicar escala e rotação antes de exportar.
- Nomes claros para objetos, malhas e materiais (`Crate_01`, `M_Wood`), uma coleção por asset.

## Pipeline
1. **Brief**: uso (Unity, Roblox, web), estilo, escala real (referência: personagem ~1,8 m), orçamento de triângulos (ex.: prop mobile 300–1500, prop PC 1–10k, Roblox: limite por mesh da plataforma — confirmar), número de materiais.
2. **Geometria**: primitivas + `bmesh` (extrusões, inset, bevel), modificadores (Bevel, Mirror, Array, Solidify, Weighted Normal) aplicados na exportação; Geometry Nodes para variações procedurais (ligar com `mundos-procedurais-abertos`).
3. **Normais e sombreado**: shade smooth por ângulo, normais para fora, sem faces duplicadas nem vértices soltos (limpeza: merge by distance, remover não-manifold).
4. **UVs**: Smart UV Project ou unwrap com costuras para assets texturados; texel density coerente; segundo canal para lightmaps se o motor precisar.
5. **Materiais PBR**: Principled BSDF (cor base, metallic, roughness, normal); low-poly estilizado = cores por material ou paleta numa textura pequena; texturas em PNG/JPG com potências de 2. Bake de texturas quando se juntam materiais.
6. **LODs e colisão**: LOD1/LOD2 com Decimate (50%/25%); colisões simples (caixas/cápsulas ou malha convexa `UCX_`/`_col` conforme o motor).
7. **Animação simples** (portas, moinhos, pickups a rodar): keyframes por código, acções com nomes, loops limpos. Personagens com rig: usar rigs existentes (Mixamo, Rigify) — rigging fino é trabalho manual.
8. **Verificar**: contar triângulos e materiais por código, bounding box em metros, render de pré-visualização (3/4 e de frente) para olhar, e reimportar o ficheiro exportado para confirmar.
9. **Exportar**:
   - **Web/three.js e Unity (glTFast)**: `.glb` com transformações aplicadas, +Y para cima (o exportador glTF converte), texturas embutidas só se convier (ver tamanho de build em `unity6-gamedev`); compressão Draco/Meshopt opcional para web.
   - **Unity (FBX)**: Apply Scalings "FBX All", Forward -Z, Up Y, sem câmaras/luzes.
   - **Roblox**: `.fbx` ou `.obj` dentro dos limites de triângulos e tamanho da plataforma; escala em studs (confirmar a conversão atual); importar pelo 3D Importer.
10. **Entregar**: ficheiros exportados, `.blend` fonte, script `.py` reutilizável com parâmetros (para gerar variantes), e capturas.

## Licenças
Assets de terceiros só com licença compatível (CC0 ideal); registar origem e licença num `CREDITS.md`. Assets gerados por IA devem ser declarados nas lojas que o exigem (Steam, itch).

## Saída
Asset(s) exportado(s) com contagem de triângulos, materiais e dimensões, render de pré-visualização, ficheiro fonte e script, notas de importação para o motor de destino.