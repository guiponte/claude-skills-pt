#!/usr/bin/env python3
"""Valida as skills do repositório.

Verifica, para cada skills/<área>/<skill>/SKILL.md:
- cabeçalho YAML com `name` (igual ao nome da pasta) e `description`;
- descrição com no máximo 1024 caracteres e sem < ou >;
- a skill aparece no README da área e no README principal;
- as skills referidas entre `crases` existem nesta coleção ou são externas conhecidas.

Uso: python3 scripts/validar.py   (sai com código 1 se houver erros)
"""
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SKILLS = RAIZ / "skills"

# Skills e plugins externos que podem ser referidos (não estão nesta coleção).
EXTERNAS = {
    "frontend-design", "deep-research", "skill-creator", "claude-api",
    "docx", "xlsx", "pptx", "pdf", "data", "expo",
    # pacotes (não são skills) que aparecem depois de "→"
    "expo-localization",
}

erros = []
nomes = {}

for ficheiro in sorted(SKILLS.glob("*/*/SKILL.md")):
    pasta = ficheiro.parent.name
    area = ficheiro.parent.parent.name
    texto = ficheiro.read_text(encoding="utf-8")
    rel = ficheiro.relative_to(RAIZ)

    cabecalho = re.match(r"^---\n(.*?)\n---\n", texto, re.S)
    if not cabecalho:
        erros.append(f"{rel}: falta o cabeçalho YAML (--- ... ---)")
        continue
    campos = dict(
        (m.group(1), m.group(2).strip().strip('"'))
        for m in re.finditer(r"^(\w+):\s*(.*)$", cabecalho.group(1), re.M)
    )
    nome = campos.get("name", "")
    descricao = campos.get("description", "")
    if nome != pasta:
        erros.append(f"{rel}: name '{nome}' devia ser '{pasta}'")
    if not descricao:
        erros.append(f"{rel}: falta a description")
    elif len(descricao) > 1024:
        erros.append(f"{rel}: description com {len(descricao)} caracteres (máximo 1024)")
    if "<" in descricao or ">" in descricao:
        erros.append(f"{rel}: description não pode ter < ou >")
    nomes[pasta] = (area, texto)

readme = (RAIZ / "README.md").read_text(encoding="utf-8")
for pasta, (area, texto) in nomes.items():
    readme_area = SKILLS / area / "README.md"
    if not readme_area.exists() or f"`{pasta}`" not in readme_area.read_text(encoding="utf-8"):
        erros.append(f"skills/{area}/README.md: falta a skill `{pasta}`")
    if f"`{pasta}`" not in readme:
        erros.append(f"README.md: falta a skill `{pasta}`")

for pasta, (area, texto) in nomes.items():
    corpo = texto.split("---", 2)[-1]
    for ref in re.findall(r"(?:skills?|ficam? com|→)\s+`([a-z0-9]+(?:-[a-z0-9]+)+)`()", corpo):
        ref = ref[0] or ref[1]
        if ref not in nomes and ref not in EXTERNAS:
            erros.append(f"skills/{area}/{pasta}: refere `{ref}`, que não existe nesta coleção")

if erros:
    print("Problemas encontrados:")
    for e in erros:
        print(" -", e)
    sys.exit(1)
print(f"OK: {len(nomes)} skills válidas.")
