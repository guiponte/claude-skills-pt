---
name: "apps-mobile-expo"
description: "Usar para criar, melhorar ou publicar apps Android e iOS com Expo/React Native (ou preparar apps nativas para as lojas): estrutura, Expo Router, UI nativa, dados offline, notificações, desempenho, testes, EAS Build/Submit/Update."
---

# Apps Android e iOS com Expo

Adaptado de expo/skills (expo-overview, expo-project-structure, eas-app-stores e outras; MIT, (c) 650 Industries, Inc. — Expo) e callstackincubator/agent-skills (react-native-best-practices; MIT, (c) 2026 Callstack Incubator). Condensado. Se o projeto estiver num ambiente com as skills oficiais da Expo instaladas (Claude Code: plugin `expo`), usa-as para o detalhe.

**O que é possível (depende do ambiente):** escrever e testar o código (TypeScript, testes unitários, versão web com Playwright). **Na app Claude não há emuladores nem telemóveis** (no Claude Code local pode haver, se estiverem instalados): o teste no dispositivo é feito pelo utilizador (Expo Go ou development build) ou num simulador remoto da Expo. Builds na cloud EAS e contas de programador (Apple Developer, Google Play) **têm custos** → aprovação.

## 1. Começar
- Confirma que é Expo (`expo` no `package.json`) e lê a versão do SDK; segue as versões de bibliotecas compatíveis com esse SDK (`npx expo install <pacote>`, nunca `npm install` de versões soltas para pacotes nativos).
- Projeto novo: `npx create-expo-app@latest`; estrutura por omissão (só em projetos novos; em existentes, segue a estrutura deles):
  - `src/app/` só rotas (Expo Router; cada ficheiro é uma rota; `_layout.tsx` para stacks/tabs; `api/*+api.ts` para rotas de servidor);
  - `src/components/` UI reutilizável (kebab-case, um export por ficheiro); `src/screens/` corpo dos ecrãs; `src/server/` só servidor; `src/utils/` com testes ao lado; `src/hooks/`; `theme.ts` com tokens.
- App = lógica pura testável (utils, estado) + ecrãs finos.

## 2. UI e navegação
- Navegação com Expo Router: stacks, tabs, modais e sheets; links tipados; deep links.
- Componentes nativos primeiro (`@expo/ui`, controlos da plataforma) em vez de imitações; respeitar Apple HIG e Material (áreas seguras, gestos de voltar, tamanhos de toque ≥ 44pt/48dp, modo escuro, texto dinâmico).
- Tokens de design num só sítio (cores semânticas, espaçamento, tipografia); sem cores soltas no código.
- Animações com Reanimated + Gesture Handler; haptics com moderação.
- Acessibilidade: `accessibilityLabel`, `accessibilityRole`, ordem de foco, contraste (ver `acessibilidade`).

## 3. Dados e funcionalidades
- Pedidos com React Query (cache, retries, offline); estado local mínimo; armazenamento: `expo-sqlite` para dados estruturados, `expo-secure-store` para tokens (nunca AsyncStorage para segredos).
- Backend: Supabase ou API própria (ver `backend-bases-dados`); chaves privadas nunca dentro da app (tudo o que está no bundle é público).
- Notificações push (`expo-notifications`), câmara, localização, ficheiros: pedir permissões no momento em que fazem sentido, com explicação; declarar as razões em `app.json` (textos de permissão iOS).
- Pagamentos dentro da app: as lojas exigem as compras na app (RevenueCat/StoreKit/Play Billing) para conteúdo digital — confirma as regras atuais.
- Código nativo próprio: Expo Modules API (Swift/Kotlin) + development build.

## 4. Desempenho (medir → otimizar → medir)
Prioridade: FPS e re-renders → tamanho do bundle → tempo de arranque (TTI) → nativo → memória → animações.
- Listas longas com FlashList/FlatList bem configuradas (sem funções e objetos novos por render nos itens).
- `useMemo`/`useCallback` só quando o profiler mostra trabalho desperdiçado.
- Imagens com `expo-image` (cache, tamanhos certos); dependências pesadas fora.
- Verificar sempre a versão da biblioteca antes de sugerir APIs.

## 5. Testes
Jest + React Native Testing Library para lógica e componentes; testes E2E (Maestro/Detox) correm no PC do utilizador ou em CI com emuladores; versão web (`npx expo start --web`) testada com `qa-webapp-playwright` para fluxos sem APIs nativas.

## 6. Builds e lojas (EAS)
- `npx --yes eas-cli@latest whoami` antes de tudo; **login feito pelo utilizador no browser** — nunca automatizar passwords nem 2FA.
- `eas build:configure` → perfis em `eas.json` (development, preview, production).
- Antes de um build na cloud, verificar `.easignore`/`.gitignore`: segredos locais (chaves de service account, `.env`) não podem ir no arquivo enviado.
- Builds: `eas build -p android|ios --profile production`. Submissão: `eas submit` para TestFlight / faixa interna do Google Play primeiro, depois produção.
- Credenciais de assinatura: reutilizar as geridas pela EAS; uma falha de build **não** autoriza revogar chaves, aceitar acordos legais ou mudar de plano.
- Atualizações OTA (`eas update`) só para JS/assets compatíveis com o build nativo (runtime version); mudanças nativas exigem novo build.
- Ficha da loja: screenshots por tamanho de ecrã, descrição, palavras-chave (ASO), política de privacidade (URL obrigatório), declarações de dados (Data Safety no Google Play, Privacy Nutrition Labels na Apple), classificação etária.
- **Aprovação humana**: builds pagos, inscrições nas lojas, submissão para revisão, publicação em produção, OTA para utilizadores reais.

## Unity/Roblox para mobile
Jogos em Unity para Android/iOS seguem `unity6-gamedev` (builds) + esta skill para as lojas; Roblox publica pela própria plataforma.

## Saída
Código com a estrutura e o caminho de cada ficheiro, testes, instruções para o utilizador testar no telemóvel, `eas.json`, checklist da loja, e as ações que precisam de aprovação (com custo).