---
name: "pecas-plastico-3d"
description: "Usar para modelar peças de plástico em CAD, prepará-las para moldagem por injeção (DFM, ângulos de saída, espessuras, nervuras, moldes) ou para impressão 3D (FDM/resina, tolerâncias, orientação, materiais, slicer), com exportação STEP/STL/3MF."
---

# Peças de plástico: CAD, moldes e impressão 3D

Para peças **físicas** com dimensões reais. Assets visuais para jogos ficam com `blender-assets-3d`; custos e plano de negócio do produto ficam fora desta skill.

## O que é possível
Verifica primeiro o que o teu ambiente tem (na app Claude, a sandbox de código; no Claude Code, o teu computador) — o que se segue foi verificado na sandbox da app Claude.
- **Na sandbox ou num computador com Python**: CAD paramétrico em Python com **build123d** (OpenCascade): sólidos, furos, cascas (`offset`), ângulos de saída (`draft`), filetes, exportação **STEP** (para CAD/fabricantes) e **STL**; **trimesh** para verificar malhas (fechada/manifold, dimensões, volume) e medir espessuras de parede por raycast. Massa = volume × densidade do material. Pré-visualizações: importar o STL no Blender (`bpy`) e renderizar pequeno.
- **Não disponível na sandbox**: SolidWorks, Fusion, Inventor, simulação de enchimento (Moldflow/Moldex3D), FEA a sério, slicers. O slicing (PrusaSlicer, OrcaSlicer, Bambu Studio, Cura) e a impressão fazem-se no PC do utilizador; tempos de impressão e gramas só vêm do slicer — não inventar. Com acesso ao computador, pode-se usar a CLI do slicer instalado.
- Cálculos de engenharia (resistência de nervuras, encaixes snap-fit, tensões simples) são estimativas analíticas com pressupostos escritos; peças estruturais ou de segurança precisam de validação com protótipo e/ou engenheiro.

## 1. Requisitos (antes de modelar)
Função, cargas e ambiente (temperatura, UV, humidade, químicos, contacto alimentar), dimensões críticas e tolerâncias, peças com que encaixa, aparência (textura, cor, transparência), quantidades (1 protótipo, 100 impressas, 10 000 injetadas) — a quantidade decide o processo.

## 2. Modelar (build123d, paramétrico)
- Todas as dimensões como parâmetros nomeados no topo do script; unidades em mm.
- Construir por features: corpo → casca → nervuras/bosses → furos → filetes → saídas.
- Guardar o script `.py` (fonte de verdade), o **STEP** (para partilhar/fabricar) e o **STL/3MF** (para imprimir).
- Verificar: sólido válido, malha fechada, dimensões dos bounds, volume e massa, espessuras mínimas/máximas, e uma pré-visualização vista e descrita.
- Assemblies: verificar interferências entre peças (interseção de sólidos com volume > 0) e folgas nos encaixes.

## 3. Desenho para moldagem por injeção (DFM)
- **Espessura de parede uniforme**: valores típicos 1,5–3 mm (PP/ABS); variações ≤ ~25% com transições suaves; paredes grossas → rechupes, empenos e ciclos longos (esvaziar com nervuras).
- **Ângulos de saída**: ≥ 1° em faces paralelas à abertura do molde (mais com textura: +1° por cada ~0,025 mm de profundidade de textura, regra comum).
- **Nervuras**: espessura 50–60% da parede, altura ≤ 3× a parede, raio na base, espaçamento ≥ 2× a parede.
- **Bosses**: ligados às paredes por nervuras, parede do boss ~60% da parede, furo para parafuso conforme a tabela do fabricante do parafuso para plásticos.
- **Raios** em todos os cantos interiores (≥ 0,5× parede) e exteriores (interior + parede).
- **Contra-saídas** (undercuts): evitar ou resolver com snap-fits bem desenhados, furos de passagem, ou mecanismos no molde (gavetas, extratores inclinados — mais caro).
- **Linha de partida, ponto de injeção, linhas de soldadura, extratores**: indicar onde fazem sentido (superfícies visíveis livres de marcas).
- **Contração** do material (ex.: PP ~1,5–2%, ABS ~0,4–0,7%, PP-GF menor e anisotrópica) — usar a ficha técnica do material escolhido.
- **Materiais comuns**: PP (barato, flexível, dobradiças vivas), ABS (rígido, bom acabamento), PC (resistente ao impacto, transparente), PA/PA-GF (técnico), PP-GF30 (rigidez), TPE (sobremoldagem). Escolher pela função e confirmar na ficha técnica.
- **Molde (nível de conceito)**: número de cavidades, tipo de canal (frio/quente), arrefecimento, extração, aço. O projeto detalhado do molde é trabalho de projetista/ferramentaria em CAD dedicado; aqui prepara-se a peça e a especificação para o pedido de orçamento.
- **Revisão DFM** automatizada: medir espessuras, procurar faces verticais sem saída, cantos vivos, paredes grossas — e listar os problemas com localização e correção.

## 4. Impressão 3D
- **Processo**: FDM (PLA fácil, PETG resistente, ABS/ASA exterior e calor, TPU flexível, PA-CF técnico) ou resina (detalhe fino, mais frágil; requer lavagem e cura, e cuidado com vapores e pele).
- **Tolerâncias FDM** (calibrar na impressora do utilizador com uma peça de teste): folga de encaixe ~0,2–0,4 mm, furos saem mais pequenos (compensar ou furar depois), paredes múltiplas da largura da linha (bico 0,4 mm → 0,8/1,2 mm).
- **Orientação**: camadas são o ponto fraco — cargas ao longo das camadas, não a separá-las; minimizar suportes; faces críticas para cima ou na mesa.
- **Desenhar para imprimir**: chanfros em vez de filetes na base, consolas ≤ ~45°, pontes curtas, furos horizontais em gota ou com teto plano, texto em relevo ≥ 0,6 mm, insertos roscados a quente para parafusos.
- **Protótipos para injeção**: a impressão valida forma, montagem e ergonomia, não a resistência nem o acabamento final.
- **Exportar** 3MF (preserva unidades) ou STL em mm; verificar malha fechada; um ficheiro por peça; incluir na entrega os parâmetros recomendados (material, altura de camada, paredes, enchimento, orientação, suportes).

## 5. Segurança e direitos
Peças que suportam pessoas, cargas suspensas, contacto alimentar, crianças pequenas (peças pequenas), elétricas ou de veículos exigem materiais certificados, normas aplicáveis e testes — assinalar sempre. Não reproduzir peças protegidas por patentes ou modelos registados para venda; ficheiros de terceiros só com licença compatível. Comprar materiais, impressoras ou pedir orçamentos/fabrico a terceiros = aprovação do utilizador.

## Saída
Script paramétrico, STEP e STL/3MF, pré-visualização, tabela de verificação (dimensões, volume, massa por material, espessuras, saídas), lista DFM ou de impressão com problemas e correções, parâmetros de impressão ou especificação para pedido de orçamento de molde, e o que precisa de teste físico.