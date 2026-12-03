#!/usr/bin/env bash
# Cria dist/<skill>.zip para cada skill, pronto a carregar no Claude.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p dist
for dir in skills/*/*/; do
  nome=$(basename "$dir")
  rm -f "dist/$nome.zip"
  (cd "$(dirname "$dir")" && zip -qr "$OLDPWD/dist/$nome.zip" "$nome")
  echo "dist/$nome.zip"
done
