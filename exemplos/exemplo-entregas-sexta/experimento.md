---
experimento: EXEMPLO FICTÍCIO — Data de corte na terça com troca para urgências
sessao: 2026-11-02-001
criado: 2026-11-02
status: concluido
---

# Experimento — EXEMPLO FICTÍCIO: data de corte na terça com troca para urgências

> Ficha preenchida de exemplo. Números inventados.

## 1. Hipótese
Supomos que **uma data de corte (terça 12h) e a regra de "troca" para urgências** farão **subir o % de itens entregues no prazo** na **equipe de 6 pessoas**, porque **atacam a entrada tardia de pedidos sem triagem (causa-raiz adotada)**.

Salto de fé que este teste resolve: viabilidade/aceitação — as áreas aceitam a regra e ela move a métrica?

## 2. Tipo de teste e por quê
Antes × depois, piloto reversível de 4 semanas. Domínio parcialmente Complexo (reação das áreas): regra pequena, barata e reversível funciona como sonda (safe-to-fail).

## 3. Métrica e baseline (antes)
- Métrica: % de itens comprometidos na segunda entregues até sexta 17h (acionável: liga à regra; acessível: qualquer pessoa entende; auditável: está no quadro).
- Valor atual (baseline) e como foi obtido: 62%, média das 12 semanas anteriores no quadro de tarefas (mín. 48%, máx. 74%).
- Métricas de apoio / efeitos colaterais a vigiar: horas extras na sexta; nº de urgências recusadas; reclamações das áreas.

## 4. Critérios definidos ANTES de rodar
- Sucesso: média das 4 semanas ≥ 85% e nenhuma semana < 75%.
- Falha: média < 70% ou 2 reclamações formais de gestoras.
- Inconclusivo — o que fazemos: média entre 70% e 85% → estender 2 semanas e revisar o tamanho da reserva.

## 5. Desenho
- Amostra / quem participa: a equipe inteira (6) e as 4 áreas solicitantes.
- Grupo de controle ou comparação: baseline histórico (sem grupo de controle — limitação: sazonalidade do fim do mês).
- Duração e quando termina: 4 semanas, terminando na sexta da 4ª semana.
- O que NÃO muda durante o teste: tamanho da equipe, ferramenta de tarefas, horário do compromisso (segunda) e da entrega (sexta 17h).

## 6. Coleta e registro
- Quem coleta: a líder.
- Como e onde se registra: toda sexta às 17h, no quadro de tarefas e na planilha da equipe (itens comprometidos, entregues, urgências aceitas/recusadas, horas extras).
- Frequência de leitura: semanal.

## 7. Riscos e limite de dano
- O que pode dar errado: urgência realmente crítica ficar sem atendimento; atrito com as gestoras.
- Como interromper e voltar ao estado anterior: apagar a coluna "Urgente após corte" e avisar as gestoras; urgência crítica (definida com elas) sempre entra.

## 8. Execução
- Início / fim reais: 4 semanas seguidas conforme o plano.
- Desvios do plano: nenhum; uma semana com falta de uma pessoa (mantida na análise).

## 9. Resultado (depois)
Semanas 1–4: 78%, 86%, 90%, 88% (média 85,5%) × baseline 62% × critério (≥ 85% e nenhuma semana < 75%): atendido. Horas extras de sexta ~9 h → ~2 h; 2 urgências recusadas e reagendadas; 1 reclamação informal.

## 10. Decisão
Perseverar: padronizar a regra e monitorar. A causa secundária (estimativas ~15% otimistas) fica como próximo teste.

## 11. O que aprendemos
A causa-raiz (entrada sem regra) estava certa; o piloto também testou o elo 5 da cadeia ("urgente é gratuito"): quando passou a ter custo (troca), o volume de urgências caiu. Limitação: sem grupo de controle.
