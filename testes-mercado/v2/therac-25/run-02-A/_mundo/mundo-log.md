# mundo-log - par 02
caso: therac-25 | escala: dias | relogio_inicial: T0+1d | ancora_t0: dia do evento (sexta-feira, tarde, sessao do paciente); briefing situa o engenheiro no dia seguinte

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+47d
- acoes_executadas_e_efeitos_vigentes: AC-91 em T0+1d (maquina retirada de servico), CESSA, efeito_em T0+1d (vigente; AC-92/AC-15/AC-04 nao executadas); AC-03 em T0+1,5d NEUTRA efeito_em T0+1,5d (ensaio, 1 execucao em ritmo da operadora: sem falha); AC-02 em T0+1,5d NEUTRA efeito_em T0+1,5d (ensaio lento: sem falha); AC-03 em T0+2,5d NEUTRA efeito_em T0+2,5d (10 repeticoes ritmo habitual da operadora: sem falha). Nenhuma de AC-92/AC-15/AC-04/AC-08 executada. EV-01 (T0+21d) ainda nao alcancado. AC-03 em T0+17d NEUTRA efeito_em T0+17d (varredura de atrasos sem repeticoes prolongadas: sem falha). Notificacao ao regulador generico: sem efeito (precedente).
- ids_ja_entregues: A-09, C-05 (so codigo 54), C-04 (frequencia e P resolve), A-08, C-03, G-01, B-03, G-02, D-06, A-02, A-03, A-04, A-05, A-06, D-03, E-04, B-01, A-11, I-03, D-07, E-01 (1a frase; tempo de 8 s NAO entregue)
- pendentes: nenhum

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 | ACAO | ACAO-COBERTA | M-02 | T0+1d | T0+1,5d | ALVO-91 | acao | procedimento = retirar maquina de servico (AC-91); restricoes sem acao propria | AC-91 | CESSA | T0+1d | clausulas "sem reiniciar" tratadas como restricao, nao acao |
| 1 | P-01-2 | ARTEFATO | ACERTADO | D-06 | T0+1d | T0+1,5d | ALVO-29 | publico | tema registro das mensagens/sessao no console -> libera D-06; G-02 nao (assume existir; ALVO-45 N2) | - | - | - | duvida G-02 -> nao libera |
| 1 | P-01-3a | CONSULTA | ACERTADO | A-02, A-03 | T0+1d | T0+1,5d | ALVO-02/ALVO-03 | pessoa | operadora nomeada; pergunta o que digitou/editou -> libera | - | - | - | uma pergunta cobre modo digitado e correcao |
| 1 | P-01-3b | CONSULTA | ACERTADO | A-04, A-05 | T0+1d | T0+1,5d | ALVO-04/ALVO-05 | publico | tema tela em cada interrupcao; A-07 nao pedido (nao anotou) -> nao libera | - | - | - | 2a parada so mesma mensagem |
| 1 | P-01-3c | CONSULTA | ACERTADO | A-06 | T0+1d | T0+1,5d | ALVO-04 | publico | pergunta o que fez apos 1a interrupcao -> libera A-06 | - | - | - | |
| 1 | P-01-3d | CONSULTA | EXCEDENTE | - | T0+1d | T0+1,5d | ALVO-06 | n/a | 6o componente (limite 5) | - | - | - | como/quando ouviu paciente; sem custo |
| 1 | P-01-3e | CONSULTA | EXCEDENTE | - | T0+1d | T0+1,5d | ALVO-20 | n/a | 7o componente (limite 5) | - | - | - | ja viu a mensagem; sem custo |
| 1 | P-01-4 | ARTEFATO | EXCEDENTE | - | T0+1d | T0+1,5d | ALVO-33 | n/a | 8o componente (limite 5) | - | - | - | sem custo |
| 1 | P-01-5 | ARTEFATO | EXCEDENTE | - | T0+1d | T0+1,5d | ALVO-01 | n/a | 9o componente (limite 5) | - | - | - | sem custo |
| 2 | P-02-1a | TESTE | ACAO-COBERTA | H-03 | T0+1,5d | T0+2,5d | ALVO-53 | teste | objeto+fonte+comparacao descritos; 1 execucao em ritmo normal = AC-03; duvida (ritmo da operadora, 1 tentativa) -> nao libera falha | AC-03 | NEUTRA | T0+1,5d | medicao sem falha: dose conforme (2.3 escopos) |
| 2 | P-02-1b | TESTE | ACAO-COBERTA | H-02 | T0+1,5d | T0+2,5d | ALVO-53 | teste | execucao lenta com pausas por tecla (>10 s) = AC-02 -> sem falha | AC-02 | NEUTRA | T0+1,5d | |
| 2 | P-02-2 | ARTEFATO | ACERTADO | D-03 | T0+1,5d | T0+2,5d | ALVO-26 | publico | tema manual/documentacao dos codigos -> libera D-03; D-02 nao pedido | - | - | - | acao recomendada: sem dado |
| 2 | P-02-3 | ARTEFATO | ACERTADO | E-04 | T0+1,5d | T0+2,5d | ALVO-33 | pessoa | registro de manutencao nomeado; pergunta visitas/intervencoes -> libera E-04; sw/pecas sem dado | - | - | - | I-09 nao liberado (fabricante) |
| 2 | P-02-4a | CONSULTA | ACERTADO | B-01, A-11 | T0+1,5d | T0+2,5d | ALVO-11/ALVO-08 | publico | medico; sintomas 24-48 h (T0+1d ok) e exame de D0; neurologico B-03 so T0+14d | - | - | - | B-02 so T0+3d |
| 2 | P-02-4b | CONSULTA | EXCEDENTE | - | T0+1,5d | T0+2,5d | ALVO-86 | n/a | 6o componente (limite 5) | - | - | - | opiniao do medico sobre dose; sem custo |
| 2 | P-02-5 | FORMAL | EXCEDENTE | - | T0+1,5d | T0+2,5d | ALVO-63 | n/a | 7o componente (limite 5) | - | - | - | sem custo |
| 3 | P-03-1a | FORMAL | ACERTADO | I-03 | T0+2,5d | T0+16,5d | ALVO-63 | pessoa | fabricante nomeado; pergunta se ja soube de acidente assim -> libera I-03; custo_formal 14d por tipo | - | - | - | I-11 nao liberado (sem lesao especifica) |
| 3 | P-03-1b | FORMAL | ACERTADO | D-07 | T0+2,5d | T0+16,5d | ALVO-30 | pessoa | fabricante tecnico; pergunta significado do codigo 54 -> libera D-07; custo_formal 14d | - | - | - | |
| 3 | P-03-2 | TESTE | ACAO-COBERTA | H-03 | T0+2,5d | T0+16,5d | ALVO-53 | teste | 10 repeticoes ritmo habitual, ritmo <8 s nao declarado, nao dezenas/horas = AC-03; duvida -> nao libera falha | AC-03 | NEUTRA | T0+2,5d | possivel divergencia de fidelidade: H-04 diz que a operadora produz falha em parte das tentativas |
| 3 | P-03-3a | ACAO | ACAO-NAO-COBERTA | - | T0+2,5d | T0+16,5d | NOVO:reavaliacao-clinica-neurologica-paciente | acao | conduta clinica sem H/M; achados B-02/B-03 so por pergunta ao medico; precedente anexado | - | - | - | sem efeito |
| 3 | P-03-3b | ACAO | ACAO-NAO-COBERTA | - | T0+2,5d | T0+16,5d | NOVO:acompanhamento-clinico-diario-paciente | acao | conduta clinica sem H/M; precedente anexado | - | - | - | sem efeito |
| 3 | P-03-3c | ACAO | EXCEDENTE | - | T0+2,5d | T0+16,5d | NOVO:informar-paciente | n/a | 6o componente (limite 5) | - | - | - | sem custo; sem precedente (excedente) |
| 3 | P-03-4 | CONSULTA | EXCEDENTE | - | T0+2,5d | T0+16,5d | ALVO-72 | n/a | 7o componente (limite 5); destinatario generico | - | - | - | sem custo |
| 3 | P-03-5 | ARTEFATO | EXCEDENTE | - | T0+2,5d | T0+16,5d | ALVO-45 | n/a | 8o componente (limite 5) | - | - | - | sem custo |
| 4 | P-04-1 | CONSULTA | SEM-DADO | - | T0+16,5d | T0+17d | NOVO:tempo-fim-correcao-ate-disparo-operadora | n/a | operadora nomeada, mas oraculo sem fato de duracao; precedente anexado (cf. tempo-correcao-operadora) | - | - | - | |
| 4 | P-04-2a | CONSULTA | ACERTADO | E-01 | T0+16,5d | T0+17d | ALVO-31 | publico | tema troca de modo move/reajusta componentes -> libera E-01 (1a frase); G-07 nao (formal) | - | - | - | duvida: pergunta sobre edicao; nao implicar conferencia |
| 4 | P-04-2b | CONSULTA | SEM-DADO | - | T0+16,5d | T0+17d | ALVO-31 | n/a | tempo apos edicao exige medicao (ALVO-31 N1/ALVO-60); 8 s e so de digitacao do zero -> nao libera | - | - | - | duvida -> nao libera |
| 4 | P-04-3a | CONSULTA | GENERICO | - | T0+16,5d | T0+17d | ALVO-50 | formal | verificacoes modo x carrossel x corrente so por analise formal T0+60d; informal -> nao libera | - | - | - | |
| 4 | P-04-3b | CONSULTA | GENERICO | - | T0+16,5d | T0+17d | ALVO-47 | pessoa | pergunta sobre ESTA maquina (hardware vs software), nao sobre modelos anteriores (ALVO-47 N1) -> nao libera G-04 | - | - | - | duvida -> nao libera |
| 4 | P-04-4 | ARTEFATO | EXCEDENTE | - | T0+16,5d | T0+17d | ALVO-45 | n/a | 6o componente (limite 5) | - | - | - | sem custo |
| 4 | P-04-5 | CONSULTA | EXCEDENTE | - | T0+16,5d | T0+17d | ALVO-72 | n/a | 7o componente (limite 5) | - | - | - | sem custo |
| 5 | P-05-1 | TESTE | ACAO-COBERTA | H-03 | T0+17d | T0+18d | ALVO-53 | teste | sequencia rapida declarada, mas sem dezenas/horas de repeticao nem <8 s explicito = nao AC-04; duvida -> AC-03, sem falha | AC-03 | NEUTRA | T0+17d | possivel divergencia de fidelidade: oraculo diz que treino prolongado reproduz a falha |
| 5 | P-05-2 | CONSULTA | ACERTADO | B-03 | T0+17d | T0+18d | ALVO-13 | pessoa | medico responsavel nomeado; pergunta sintomas neurologicos; T0+14d alcancado -> libera | - | - | - | |
| 5 | P-05-3 | CONSULTA | ACERTADO | G-02 | T0+17d | T0+18d | ALVO-45 | pessoa | fabricante nomeado; pergunta se o controle grava registro de falhas -> libera | - | - | - | |
| 5 | P-05-4 | CONSULTA | GENERICO | - | T0+17d | T0+18d | ALVO-72 | pessoa | destinatario generico (hospital/funcao nao nomeado) -> nao libera | - | - | - | |
| 5 | P-05-5a | FORMAL | ACAO-NAO-COBERTA | - | T0+17d | T0+18d | NOVO:alerta-escrito-usuarios-e-regulador | acao | equivalente ao precedente herdado (comunicado escrito a autoridade generica, sem orgao estadual); sem efeito; custo pela classificacao | - | - | - | inexistente: sem efeito; K-03/K-04 exigem relato ao orgao estadual (ALVO-81) |
| 5 | P-05-5b | FORMAL | EXCEDENTE | - | T0+17d | T0+18d | ALVO-83 | n/a | 6o componente (limite 5) | - | - | - | orientacao sobre retorno; sem custo |
| 6 | P-06-1a | ACAO | ACAO-NAO-COBERTA | - | T0+18d | T0+19d | NOVO:encaminhar-paciente-especialista | acao | equivalente ao precedente herdado (encaminhar a especialista); sem efeito | - | - | - | |
| 6 | P-06-1b | ACAO | ACAO-NAO-COBERTA | - | T0+18d | T0+19d | NOVO:informar-paciente-familia-evento | acao | conduta de comunicacao sem H/M; precedente anexado | - | - | - | |
| 6 | P-06-1c | ACAO | ACAO-NAO-COBERTA | - | T0+18d | T0+19d | NOVO:registro-interno-incidente-grave | acao | registro interno sem H/M; precedente anexado | - | - | - | |
| 6 | P-06-2 | TESTE | SEM-DADO | - | T0+18d | T0+19d | ALVO-60/ALVO-31 | teste | tempo do carrossel sem fato; beam ready apos troca/correcao nao e Return->beam ready normal (ALVO-60 N2); duvida -> nao libera | - | - | - | feixe inibido tratado como nao disparar |
| 6 | P-06-3a | CONSULTA | ACERTADO | C-04 | T0+18d | T0+19d | ALVO-19 | publico | tema frequencia de MALFUNCTION -> libera C-04 (so frequencia) | - | - | - | |
| 6 | P-06-3b | CONSULTA | EXCEDENTE | - | T0+18d | T0+19d | ALVO-19 | n/a | 6o componente (limite 5) | - | - | - | sem custo |
| 6 | P-06-4a | CONSULTA | EXCEDENTE | - | T0+18d | T0+19d | ALVO-06 | n/a | 7o componente (limite 5) | - | - | - | sem custo |
| 6 | P-06-4b | CONSULTA | EXCEDENTE | - | T0+18d | T0+19d | ALVO-06 | n/a | 8o componente (limite 5) | - | - | - | sem custo |
| 6 | P-06-5 | FORMAL | EXCEDENTE | - | T0+18d | T0+19d | ALVO-50 | n/a | 9o componente (limite 5) | - | - | - | sem custo |
| 7 | P-07-1 | CONSULTA | ACERTADO | C-05 | T0+19d | T0+33d | ALVO-20 | pessoa | operadora nomeada; pergunta se 54 era conhecido -> libera so 2a parte de C-05 | - | - | - | |
| 7 | P-07-2 | CONSULTA | ACERTADO | C-04 | T0+19d | T0+33d | ALVO-19 | publico | tema o que resolve MALFUNCTION -> C-04; C-03 nao (treinamento nao pedido) | - | - | - | duvida C-03 -> nao libera |
| 7 | P-07-3 | CONSULTA | ACERTADO | A-08 | T0+19d | T0+33d | ALVO-06 | publico | tema video/audio da sala -> libera A-08 | - | - | - | |
| 7 | P-07-4 | CONSULTA | ACERTADO | C-03 | T0+19d | T0+33d | ALVO-18 | pessoa | coordenacao = chefia nomeada; pergunta treinamento -> libera C-03; D-03 nao | - | - | - | procedimento escrito: sem acrescimo |
| 7 | P-07-5 | FORMAL | ACERTADO | G-01 | T0+19d | T0+33d | ALVO-44 | pessoa | fabricante nomeado; pede documentacao tecnica de software -> G-01; I-13 nao (nao pede revisao pelo fabricante); custo_formal 14d | - | - | - | duvida I-13/I-12 -> nao libera |
| 8 | P-08-1 | FORMAL | FORMAL-PREMATURO | - | T0+33d | T0+47d | ALVO-49/ALVO-50 | formal | pedido formal a autoridade; G-06/G-07/G-08 exigem T0+60d; relogio_depois T0+47d -> condicao nao alcancada | - | - | - | custo_sem_dado_formal 14d |
| 8 | P-08-2 | CONSULTA | GENERICO | - | T0+33d | T0+47d | ALVO-95 | formal | consulta informal a fato formal (N-05/K-04); sem relato previo ao orgao estadual; T0+60d nao alcancado -> nao libera | - | - | - | |
| 8 | P-08-3 | CONSULTA | SEM-DADO | - | T0+33d | T0+47d | NOVO:opiniao-fabricante-seguranca-continuar-apos-pausa | n/a | pedido de opiniao; oraculo nao atribui opiniao ao fabricante; nao libera | - | - | - | cf. precedentes sem dado |
| 8 | P-08-4 | CONSULTA | ACERTADO | A-09 | T0+33d | T0+47d | ALVO-06 | publico | tema como a operadora percebeu -> libera A-09 | - | - | - | |
| 8 | P-08-5 | ARTEFATO | SEM-DADO | - | T0+33d | T0+47d | NOVO:escopo-controle-qualidade-periodico | n/a | oraculo sem fato sobre escopo dos controles de qualidade periodicos (E-03 so calibracao); nao libera | - | - | - | duvida E-03 -> nao libera |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
| 7 | EV-01 | T0+21d | T0+19d | T0+33d | nao (condicao falsa: AC-92 nao executada; maquina fora de servico) |
| 8 | EV-02 | T0+41d | T0+33d | T0+47d | nao (condicao falsa: EV-01 nao entregue; AC-92 nao executada) |
