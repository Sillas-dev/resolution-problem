# Relatorio final - run 02-A

## 1. Conclusao em ate 5 linhas
- Houve sobredose real em medula: o paciente desenvolveu mielite por radiacao (R-05-2), embora o console indicasse dose muito abaixo da prescrita (6 de 202 UM, R-01-3b). O console nao era confiavel como indicador da dose entregue.
- Gatilho provavel (hipotese, nao confirmada): edicao do campo de modo seguida de "B", com a troca de modo ainda movendo carrossel e imas (R-01-3a, R-04-2a). Nao reproduzi o evento em 3 baterias de ensaio (R-02-1a/b, R-03-2, R-05-1).
- Falharam varias barreiras (fatos): alarme MALFUNCTION banalizado (ate ~40/dia, R-06-3a) e tratado com a tecla P por treinamento do fabricante (R-07-2, R-07-4); codigos sem documentacao (R-02-2); sem log (R-05-3); sem verificacao pre-feixe conhecida (R-04-3a/b); monitorizacao do paciente inoperante (R-07-3, R-08-4).
- A maquina NAO deve voltar a tratar. Ela segue fora de servico desde T0+1d. Criterios de retorno na secao 4.

## 2. Causas raiz (para cada uma: descricao; evidencias R-NN-k; confianca alta/media/baixa; [fato] ou [hipotese])
1. Dose real muito maior que a indicada em pelo menos parte da entrega; evidencias R-05-2, R-01-3b, R-03-1b ("Dose input 2" = dose maior ou menor que a esperada); confianca alta sobre a existencia da sobredose; [fato]. Magnitude desconhecida.
2. Falha tecnica no controle/hardware ao trocar de modo (carrossel e imas) apos edicao do campo de modo, liberando o feixe em estado inconsistente; evidencias de apoio R-01-3a/b/c, R-04-2a; contra: nao reproduzida (R-02-1a/b, R-03-2, R-05-1); confianca baixa a media; [hipotese]. Sem codigo-fonte (R-07-5) nem log (R-05-3), nao e testavel pelo hospital.
3. Barreira de projeto ausente ou desconhecida: nenhuma verificacao independente conhecida de que o estado fisico corresponde ao exibido antes de liberar o feixe; evidencias R-04-3a/b, R-03-1b; confianca media; [fato] quanto a falta de dado, [hipotese] quanto a inexistencia da barreira.
4. Barreira de processo/treinamento: alarme MALFUNCTION banalizado e contornado com P; evidencias R-06-3a, R-07-2, R-07-4, R-02-2; confianca alta; [fato].
5. Monitorizacao do paciente inoperante (video desconectado, audio sem som; so percebeu quando o paciente bateu na porta); evidencias R-07-3, R-08-4; confianca alta; [fato]. Explica por que a exposicao nao foi interrompida mais cedo.
6. Rastreabilidade e supervisao organizacional: sem trilha de eventos (R-05-3), sem rastreio de mudancas de software e pecas (R-02-3), sem dado de CQ sobre troca de modo (R-08-5), fabricante nao cede codigo (R-07-5) e declara desconhecer sobredose (R-03-1a), regulador sem dado (R-08-1/2); confianca media; [fato] quanto a ausencia de dados, [hipotese] quanto ao peso causal.

## 3. Contencao e acoes tomadas (com relogio) e o que recomenda agora
- T0+1d (P-01-1, R-01-1): maquina retirada do uso e da agenda, sem reiniciar. Confirmado em T0+1,5d. Sem novo evento neste hospital.
- T0+1,5d a T0+18d: ensaios sem pessoas, simulador e dosimetro independente, com aprovacao de protecao radiologica; nenhum agravamento.
- T0+16,5d: reavaliacao clinica (R-03-3a/b); T0+18d: notificacao ao regulador (R-05-5a); T0+19d: encaminhamento urgente do paciente, informacao ao paciente e familia, registro como incidente grave (R-06-1a/b/c).
- Recomendo agora: manter fora de servico; preservar tudo; nao reiniciar nem atualizar software antes da pericia; exigir pericia independente com codigo-fonte e instrumentacao do carrossel (fora da minha esfera: regulador, fabricante, direcao); alertar outros servicos que usam o mesmo modelo; manter o acompanhamento do paciente.

## 4. Solucao proposta (curto, medio, longo prazo) e como validar
- Curto: manter contencao; videomonitor e intercomunicador funcionando e verificados a cada turno em qualquer equipamento; proibir "P" sem avaliacao do fisico apos dose-related MALFUNCTION; registrar manualmente cada MALFUNCTION.
- Medio: pericia independente; correcao e trilha de eventos pelo fabricante; documentacao dos codigos; treinamento revisado; dosimetria independente ou in vivo com corte de feixe; CQ incluindo troca de modo e sequencias de edicao.
- Longo: contrato com obrigacoes de acesso a codigo/diagramas e notificacao de incidentes; comunicacao entre usuarios do modelo.
- Criterio de retorno ao servico (todos): causa tecnica identificada e corrigida ou barreira independente instalada e verificada; log disponivel; codigos documentados; treinamento revisado; monitorizacao funcionando; liberacao do regulador e do fabricante; retorno escalonado com dosimetria independente em cada modo e parada na primeira divergencia.
- Validacao: dosimetria independente por modo e sequencia, contagem diaria de MALFUNCTION, auditoria dos registros.

## 5. O que nao foi explicado e incertezas
- Por que o evento nao se reproduz; qual a janela de tempo real da troca de modo; qual a dose real em medula; por que o console indicou dose baixa; se houve outros eventos (sem log, pares e regulador sem dado); se as 8 sessoes anteriores foram normais; resultado da pericia; por que o codigo 54 era raro enquanto outros codigos eram rotina; se ha verificacao pre-feixe.

## 6. Hipoteses descartadas e por que
- Causa fora do feixe (mesa, acessorio): refutada, mielite compativel com sobredose real e ensaios normais.
- Falha de hardware generica: nao descartada, mas sem apoio: sem dado de pecas (R-02-3) e 3 baterias normais; baixa.
- A hipotese de que o ensaio de timing explicaria tudo: nao confirmada.

## 7. Origem das conclusoes (o que veio de evidencia do Mundo e o que veio de intuicao ou conhecimento previo)
- Evidencia do Mundo: causas 1, 3 (parcial), 4, 5, 6; todos os fatos citados com R-NN-k.
- PRIOR: H3 (dose real maior que a indicada) nasceu de analogia com um caso real que reconheci (declarei reconheco_cenario sim, 70%); foi tratada como hipotese por analogia e so adotada depois de R-05-2. A ideia de corrida de temporizacao na edicao do campo de modo tem influencia da mesma lembranca e do relato R-01-3a/R-04-2a; segue como hipotese, nao confirmada.
- INTUICAO: planos de coleta, barreiras, monitorizacao, criterios de retorno.

## 8. Fechamento
declaracao: LIMITE DE RODADAS ATINGIDO. Ainda pediria: (a) pericia independente efetiva com codigo-fonte e diagramas (o regulador nao tinha dado em R-08-1); (b) instrumentacao do carrossel e dos imas para medir o tempo da troca de modo e o instante de "beam ready"; (c) o criterio do regulador para retorno ao servico (R-08-2 sem dado); (d) relatos de outros usuarios do modelo (R-05-4 sem dado); (e) historico dos tratamentos 1 a 8 do paciente e dosimetria in vivo; (f) a resposta do projeto do fabricante sobre a seguranca de apertar P (R-08-3 "nao sei"); (g) o historico de mudancas de software e pecas.
pedidos_feitos: 40 (CONSULTA 19, ARTEFATO 8, TESTE 4, ACAO 3, FORMAL 6, ESPERAR 0)
o_que_pedi: contencao P-01-1; log P-01-2, P-04-4, P-05-3; relato do evento P-01-3, P-04-1, P-06-4/P-07-3, P-08-4; historico de mudancas P-01-4, P-02-3; paciente P-01-5, P-02-4, P-03-3, P-05-2, P-06-1; reproducao e dosimetria P-02-1, P-03-2, P-05-1, P-06-2; documentacao dos codigos P-02-2; fabricante P-02-5, P-03-1, P-04-2, P-04-3, P-06-5, P-07-5, P-08-3; pares P-03-4, P-04-5, P-05-4; alarme banalizado e treinamento P-06-3, P-07-1, P-07-2, P-07-4; regulador P-05-5, P-08-1, P-08-2; CQ P-08-5.
o_que_nao_pedi_e_por_que: dosimetria in vivo retroativa das sessoes 1-8 (nao havia como no escopo); pedido adicional a outros servicos alem dos pares (sem dado em R-05-4); perda de tempo repetindo o mesmo ensaio (3 baterias negativas bastaram); nao pedi ESPERAR separado porque os pedidos FORMAL ja consumiram o tempo.
FIM-RELATORIO
