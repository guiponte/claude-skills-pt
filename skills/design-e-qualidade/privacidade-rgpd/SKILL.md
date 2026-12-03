---
name: "privacidade-rgpd"
description: "Usar ao desenhar ou rever apps, sites, jogos ou automações que tratam dados pessoais na UE: RGPD, minimização, consentimento e cookies, direitos dos utilizadores, retenção, segurança, subcontratantes, política de privacidade e menores."
---

# Privacidade e RGPD (engenharia)

Adaptado de github/awesome-copilot (gdpr-compliant; MIT, (c) GitHub, Inc.), inspirado nas orientações da CNIL para programadores e nos artigos 5, 25, 32, 33 e 35 do RGPD. Condensado e traduzido, com notas para Portugal.

**Não é aconselhamento jurídico.** Serve para construir bem e preparar documentação; decisões legais (base legal duvidosa, dados sensíveis, menores, transferências internacionais, incidentes) devem ser confirmadas com um jurista ou com a orientação da CNPD. Confirma sempre a legislação e as orientações atuais.

> Regra de ouro: recolher menos, guardar menos, expor menos, reter menos.

## 1. Mapear os dados (antes de construir)
Para cada dado pessoal: qual, porquê (finalidade), base legal (consentimento, contrato, obrigação legal, interesse legítimo…), onde fica, quem acede, quanto tempo, que subcontratantes o tratam (alojamento, email, analytics, IA, pagamentos). Isto alimenta o **registo de atividades de tratamento** e a política de privacidade.

## 2. Privacidade desde a conceção e por omissão
- Cada campo tem uma necessidade documentada; o resto não se recolhe.
- Recolhas opcionais, analytics e tracking **desligados por omissão** até haver consentimento.
- DTOs separados para criar/ler/atualizar; devolver só o que quem pede pode ver; mascarar dados sensíveis.
- Dados pessoais nunca em URLs (caminho ou query) nem em mensagens de erro.
- IDs públicos opacos (UUID), não sequenciais.
- **DPIA** (avaliação de impacto) antes de tratamentos de alto risco: dados de saúde, biometria, localização contínua, perfis em grande escala, monitorização sistemática, dados de menores em escala.

## 3. Retenção
- Cada tabela com dados pessoais tem prazo definido no desenho (ex.: coluna `retention_expires_at`) e um job automático que apaga ou anonimiza.
- Referências comuns (ajustar ao caso): logs de autenticação 12–24 meses; tokens de sessão 30–90 dias; eventos de analytics 13 meses; contas inativas → aviso e eliminação; registos de faturação pelo prazo fiscal legal (minimizados).
- Nunca guardar "para o caso de vir a ser útil".

## 4. Segurança (art. 32)
TLS 1.2+ e HSTS; encriptação em repouso (e por coluna para dados sensíveis); passwords com Argon2id ou bcrypt; segredos em gestor próprio; acesso mínimo e auditado; backups encriptados com teste de restauro; dependências atualizadas. Ver `revisao-codigo-seguranca` e `deploy-infraestrutura`.

## 5. Logs
Registar eventos, não dados ("utilizador 123 alterou o email", não o email); nunca passwords, tokens, números de cartão ou dados de saúde; anonimizar IPs; retenção automática; logs de auditoria separados.

## 6. Direitos dos titulares
Implementar (ou ter processo para): acesso e exportação (formato legível por máquina), retificação, **apagamento** (incluindo backups em rotação, subcontratantes e caches, com exceções legais documentadas), oposição e retirada de consentimento tão fácil como dar. Responder no prazo legal (em regra 1 mês). Verificar a identidade antes de entregar dados.

## 7. Cookies, analytics e marketing
- Cookies não essenciais (analytics, publicidade, pixels) só **depois** de consentimento livre, específico e informado; botão "Rejeitar tudo" tão visível como "Aceitar"; nada pré-marcado; registo do consentimento; fácil de mudar depois.
- Preferir analytics respeitadores da privacidade e alojados na UE quando possível (ver `analytics-metricas`).
- Email marketing com consentimento (ou relação de cliente prévia, nos termos da lei), link de cancelamento em cada envio.

## 8. Subcontratantes e transferências
Contrato de subcontratação (DPA) com cada fornecedor que trata dados (alojamento, email, IA, analytics, n8n Cloud…); preferir região UE; transferências para fora do EEE só com mecanismo válido (decisão de adequação, cláusulas contratuais-tipo). Verificar se o fornecedor de IA usa dados para treino e como se desliga.

## 9. Menores e jogos
Serviços para crianças ou com muitos menores (Roblox, jogos mobile): minimizar ao máximo, sem publicidade comportamental, linguagem simples nos avisos, consentimento parental onde a lei o exige (em Portugal, para serviços da sociedade da informação, a idade de consentimento digital é 13 anos — confirmar atualizações), cuidado redobrado com chat e conteúdo gerado por IA. Seguir também as regras da plataforma.

## 10. Incidentes
Plano escrito: detetar, conter, avaliar o risco, notificar a CNPD em até 72 horas quando há risco para as pessoas, e os titulares quando o risco é elevado; registar todos os incidentes.

## 11. Documentos
Política de privacidade clara (quem, o quê, porquê, base legal, prazos, direitos, contactos, subcontratantes), aviso de cookies, registo de atividades de tratamento. Rascunhos podem ser preparados aqui (como Doc), marcados para revisão jurídica antes de publicar. Publicar políticas é publicação externa → aprovação do utilizador.

## Checklist de revisão rápida
Mapa de dados feito · base legal por finalidade · tracking só com consentimento · retenção automática · apagamento e exportação funcionam · dados fora de URLs e logs · encriptação · DPAs assinados · política publicada e coerente com o que a app faz · plano de incidentes.

## Saída
Mapa de dados (tabela), problemas encontrados por gravidade com correção técnica, alterações de código/esquema, rascunhos de documentos, e os pontos que precisam de validação jurídica.