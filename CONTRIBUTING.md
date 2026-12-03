# Como contribuir

Obrigado por quereres ajudar! Há três formas simples:

1. **Reportar um problema:** abre uma *issue* a dizer que skill, o que pediste ao Claude e o que correu mal.
2. **Melhorar uma skill:** corrige passos desatualizados, acrescenta verificações ou exemplos, e abre um *pull request*.
3. **Propor uma skill nova:** abre primeiro uma *issue* com a ideia para evitar trabalho duplicado.

## Regras para uma skill

- Uma pasta por skill em `skills/<área>/<nome-em-minusculas-com-hifens>/` (escolhe a área que encaixa ou propõe uma nova), e acrescentá-la ao `README.md` da área e ao README principal, com um `SKILL.md`.
- Cabeçalho YAML com `name` (igual ao nome da pasta) e `description`: uma frase que diz **quando** usar a skill, com as palavras que alguém usaria no pedido.
- Escrita em **português de Portugal**, direta e prática.
- Dizer **como verificar** o resultado e **o que entregar** no fim.
- Ações com custo, publicações, credenciais e ações irreversíveis ficam sempre sujeitas a aprovação do utilizador.
- Sem dados pessoais, chaves de API ou caminhos do teu computador.
- Diz o que a skill precisa (Python, Playwright, Blender...) e o que fazer quando não está disponível: a skill tem de funcionar na app Claude e no Claude Code.
- Skills referidas pelo nome têm de existir nesta coleção; as externas (da Anthropic, por exemplo) identificam-se como tal e são opcionais.

## Licenças

Este repositório é MIT. Só aceitamos adaptações de projetos com licenças compatíveis (MIT, Apache 2.0, BSD...). Nada com licenças "não comercial" (CC BY-NC), "sem derivados" ou com notas a proibir redistribuição. Indica a origem e a licença no início do `SKILL.md` e acrescenta-a a `THIRD_PARTY_NOTICES.md`.

## Testar antes de enviar

1. Corre `python3 scripts/validar.py` (o mesmo teste corre automaticamente em cada *pull request*).
2. Instala a skill (ver README) e experimenta-a com 2 ou 3 pedidos reais. Indica no *pull request* o que testaste e onde.
