---
name: "localizacao-i18n"
description: "Usar para preparar apps, sites e jogos para várias línguas e mercados: extrair textos, chaves e ficheiros de tradução, plurais e formatos (ICU, Intl), datas e moedas, RTL, pseudo-localização, glossário, tradução com revisão, Unity Localization e Roblox."
---

# Localização e internacionalização

Baseada nas normas Unicode CLDR/ICU MessageFormat, na API `Intl` do JavaScript, nas recomendações do W3C (idioma e direção do texto) e na documentação do Unity Localization e da Roblox. SEO multilíngue (`hreflang`) fica com `seo-e-ia-seo`; textos de marketing com `copy-e-conversao`.

**i18n** = preparar o produto para qualquer língua (engenharia). **l10n** = adaptar a uma língua/mercado concreto (tradução, formatos, cultura).

## 1. Decidir
Que línguas e porquê (dados de tráfego, wishlists da Steam por país, turistas em sites de restaurantes locais), por que ordem, e quem revê cada língua. Português: distinguir `pt-PT` de `pt-BR` (vocabulário e tratamento diferentes).

## 2. Internacionalizar o código
- **Nenhum texto visível no código**: tudo em ficheiros de recursos com chaves semânticas (`checkout.pay_button`), não o texto em inglês como chave.
- Bibliotecas: web/React → i18next/react-i18next ou FormatJS (`react-intl`); Next.js → next-intl; Expo → `expo-localization` + i18next; Unity → pacote **Localization** (String Tables, Asset Tables, Smart Strings); Roblox → **LocalizationTables** com tradução automática da plataforma e `LocalizationService`/`Translator` para texto dinâmico.
- **Mensagens completas com variáveis**, nunca concatenar frases (`"Tens " + n + " moedas"` parte noutras línguas). Usar ICU MessageFormat:
  `{count, plural, one {# moeda} other {# moedas}}` — outras línguas têm mais formas de plural (CLDR); género com `select`.
- **Formatos com `Intl`** (ou equivalentes do motor): `Intl.NumberFormat` (moeda e separadores), `Intl.DateTimeFormat`, `Intl.RelativeTimeFormat`, `Intl.ListFormat`, `Intl.Collator` para ordenar. Guardar datas em UTC e mostrar no fuso do utilizador. Preços por mercado definidos, não só convertidos.
- **Layout elástico**: textos crescem 30–50% (alemão, português); nada de larguras fixas nem texto dentro de imagens; fontes com os caracteres necessários (CJK, cirílico; em Unity, TextMeshPro com fallback fonts).
- **RTL** (árabe, hebraico): `dir="rtl"`, propriedades CSS lógicas (`margin-inline-start`), ícones direcionais espelhados.
- Idioma: detetar do sistema/browser, permitir mudar manualmente e lembrar a escolha; `lang` no HTML.

## 3. Testar antes de traduzir
- **Pseudo-localização**: gerar uma língua falsa que alonga ~40% e acentua (`[Ĥéĺĺö ŵöŕĺð ···]`) para encontrar textos fixos no código, cortes e concatenações.
- Script que verifica: chaves em falta ou a mais em cada língua, variáveis/placeholders iguais ao original, sintaxe ICU válida, HTML equilibrado.
- Capturas de ecrã por língua (Playwright para web) para rever cortes e quebras.

## 4. Traduzir
- **Glossário** (termos do produto/jogo, nomes que não se traduzem) e **guia de estilo** por língua (tu/você, formalidade, tom).
- Dar contexto a cada chave (onde aparece, limite de caracteres, captura).
- Tradução por IA é um bom primeiro rascunho, sempre com glossário e contexto, mas **textos legais, preços, lojas e marketing devem ser revistos por um falante nativo** antes de publicar.
- Formatos de ficheiro: JSON/YAML (web), `.po` (gettext), XLIFF, CSV (Unity/Roblox) — converter sem perder plurais nem comentários.
- Plataformas de gestão de traduções (Crowdin, Lokalise, Weblate) quando há várias línguas e tradutores; têm custos → aprovação.

## 5. Localizar além do texto
Imagens e vídeos com texto, áudio/dobragem, exemplos culturais, cores e símbolos, formatos de morada e telefone, unidades, métodos de pagamento, requisitos legais por país (políticas, classificações etárias), páginas das lojas (Steam, App Store, Google Play) e palavras-chave por língua.

## 6. Manter
Novas chaves entram só com texto de origem e contexto; CI falha se faltar uma chave na língua de referência; línguas incompletas usam fallback (`pt-PT` → `pt` → `en`) sem mostrar chaves cruas.

## Saída
Configuração i18n, textos extraídos para ficheiros de recursos, mensagens ICU corretas, script de verificação, pseudo-localização com capturas, glossário e guia de estilo, traduções marcadas como "rascunho" ou "revistas", e o que precisa de revisão nativa antes de publicar.