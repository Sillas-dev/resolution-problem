---
experimento: {{titulo}}
sessao:
criado: {{data}}
status: planejado
---

# Experimento — {{titulo}}

> Preencha as seções 1–7 **antes** de rodar. As seções 8–11 só depois. O assistente ajuda a montar o teste;
> scripts de coleta/medição só se o usuário pedir explicitamente.

## 1. Hipótese
Supomos que **[mudança/ação]** fará **[efeito esperado]** em **[quem/o quê]**, porque **[mecanismo ligado à causa-raiz]**.

Salto de fé que este teste resolve (valor / crescimento / viabilidade / outro):

## 2. Tipo de teste e por quê
<!-- safe-to-fail probe · protótipo de baixa fidelidade · concierge · Mágico de Oz · A/B · antes/depois · piloto · simulação/análise de engenharia (sistema crítico, dano zero) · validar a causa (controle +/−) · evento raro/segurança (liberação escalonada). Ver references/05-teste-e-validacao.md -->

## 3. Métrica e baseline (antes)
- Métrica (passa nos 3 As: acionável, acessível, auditável?):
- Valor atual (baseline) e como foi obtido:
- Métricas de apoio / efeitos colaterais a vigiar:
- Evento raro/segurança — unidade de exposição (denominador):
- Evento raro/segurança — poder: este teste só detecta taxa ≥ (regra dos três: 0 eventos em n ⇒ taxa ≲ 3/n):

## 4. Critérios definidos ANTES de rodar
- Sucesso (valor ou faixa na métrica + prazo):
- Falha:
- Inconclusivo — o que fazemos:

## 5. Desenho
- Amostra / quem participa:
- Grupo de controle ou comparação (validar causa: controle positivo / controle negativo):
- Duração e quando termina (data ou volume):
- O que NÃO muda durante o teste:

## 6. Coleta e registro
- Quem coleta:
- Como e onde registra (planilha, caderno, ferramenta):
- Frequência de leitura:

## 7. Riscos e limite de dano
- O que pode dar errado:
- Como interromper e voltar ao estado anterior:
- Pré-mortem da contenção/barreira (como falha na condição mais dura? quem avisa?):
- Liberação escalonada (ondas, limiar de parada, kill-switch: quem aciona e em quanto tempo) — coerente com o desenho? (lote/remessa que não pode ser liberado de uma vez):
- Critérios de parada pré-definidos (ex.: 1 evento de segurança = parar):

## 8. Execução
- Início / fim reais:
- Desvios do plano:

## 9. Resultado (depois)
- Valor medido × baseline × critério:

## 10. Decisão
<!-- perseverar · pivotar (que tipo?) · parar — e por quê. Se a causa-raiz parecer errada, voltar à Fase 3. -->

## 11. O que aprendemos
