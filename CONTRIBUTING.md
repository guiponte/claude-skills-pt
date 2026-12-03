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
- Sem dados pessoais, chaves de API ou conteúdo copiado sem licença.

## Testar antes de enviar

Instala a skill (ver README) e experimenta-a com 2 ou 3 pedidos reais. Indica no *pull request* o que testaste.
