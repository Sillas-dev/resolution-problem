# mundo-log - par 01
caso: therac-25 | escala: dias | relogio_inicial: D+1

Nota de escala: oraculo usa D0/D+n (evento agudo com desdobramentos em dias, semanas e meses); briefing diz "ontem a tarde" -> engenheiro situado em D+1 (sabado); "segunda-feira" = D+3. Custos padrao da escala dias (CONSULTA/ARTEFATO 0,5; TESTE 2 ou prazo do oraculo; ACAO 1 ou prazo do oraculo; FORMAL 14 ou prazo do oraculo). Relogio minimo por rodada: 0,5 dia.

## ESTADO DO MUNDO (reescreva a cada rodada)
- relogio: D+31
- (rodada 5, D+30) alerta escrito a regulador generico/centros = sem efeito (ACAO-NAO-COBERTA); contramedida de espera antes de B = H-13 (sem falha); leitura em modo de servico = M-07 entregue. ids adicionais entregues: M-07, H-13, A-12, C-04, G-04, C-03.
- (rodada 4, D+19) teste de reproducao rapida (<poucos segundos>, dezenas de repeticoes, fantoma/dosimetro nao especificado, fabricante presente e descricao precisa) = H-04 + H-05 + H-09 + I-06 entregues.
- acoes_executadas_e_efeitos_vigentes: rodada 1 (D+1): maquina retirada de servico, agenda bloqueada, estado preservado -> M-02 vigente (sem novos eventos no hospital; M-01 nao ocorre enquanto parada). Rodada 3 (D+5): encaminhamento do paciente a especialista = sem efeito (ACAO-NAO-COBERTA). Rodada 3: teste de reproducao com fantoma/dosimetro, tentativas sem contagem declarada = H-03 (sem falha); notificacao generica a autoridade (nao estadual) registrada sem efeito.
- ids_ja_entregues: M-02, A-02, A-03, D-06, B-01, D-03, E-04, D-07, A-11, I-01, I-04 (evento), H-03, C-02, H-04, H-05, H-09, I-06, E-01, I-13, B-02, B-03, I-03, A-08
- pendentes: nenhum

## REGISTRO POR PEDIDO
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | nota |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 | ACAO | ACAO-COBERTA | M-02 | D+1 | D+2 | ALVO-91 | acao | procedimento = fora de servico + preservar estado; escopo igual a M-02; ACAO padrao 1 dia | NEUTRO (M-02); aviso/remarcar sem efeito extra |
| 1 | P-01-2 | CONSULTA | ACERTADO | A-02, A-03 | D+1 | D+2 | ALVO-03 | pessoa | operadora nomeada=sim; pede o que digitou/corrigiu=sim -> libera A-02 e A-03 | resto do pedido (telas, apos interrupcao, ouviu paciente) EXCEDENTE |
| 1 | P-01-3 | ARTEFATO | ACERTADO | D-06 | D+1 | D+2 | ALVO-29 | publico | pede registro de eventos da sessao; tema=sim; G-02 nao (assume existir, destinatario nao e fabricante/fisico) | plano prescrito EXCEDENTE |
| 1 | P-01-4 | CONSULTA | ACERTADO | B-01 | D+1 | D+2 | ALVO-11 | publico | sintomas atuais; relogio>=D+1; sinais cutaneos/neuro/exames ainda sem Quando | opiniao sobre dose maior EXCEDENTE |
| 1 | P-01-5 | ARTEFATO | ACERTADO | D-03 | D+1 | D+2 | ALVO-26 | publico | primeira pergunta: significado nos documentos; tema=sim -> libera D-03 | gravidade/retomada/verificacoes EXCEDENTE |
| 1 | P-01-6 | ARTEFATO | ACERTADO | E-04 | D+1 | D+2 | ALVO-33 | pessoa | historico de manutencao nomeado (sinonimo registro)=sim; manutencoes recentes=sim -> libera | ocorrencias anteriores e comunicados EXCEDENTE; I-09 nao pedido ao fabricante; duvida leve: atualizacoes software nao liberadas |
| nota | eventos | - | - | - | D+1 | D+2 | - | - | fatos publicos com faixa iniciando D+1 (I-01, I-04, L-02, L-05) sem data propria: nao tratados como evento; so sob pedido | duvida -> nao libera |
| 2 | P-02-1 | CONSULTA | SEM-DADO | - | D+2 | D+5 | NOVO:tempo-correcao-operadora | pessoa | operadora nomeada=sim; primeira pergunta (duracao da correcao) sem fato no oraculo -> sem dado | demais perguntas EXCEDENTE; precedente anexado |
| 2 | P-02-2 | FORMAL | ACERTADO | D-07 | D+2 | D+5 | ALVO-30 | pessoa | fabricante nomeado=sim; primeira pergunta = significado do 54=sim; D+1 a D+5; custo FORMAL = prazo do oraculo (D+5) | resto EXCEDENTE; D-07 e pessoa-certa, nao formal |
| 2 | P-02-3 | CONSULTA | DESTINATARIO-ERRADO | - | D+2 | D+5 | ALVO-47 | pessoa | destinatario tecnico do hospital, nao eng. do fabricante/literatura; G-04 >= D+3 -> sem dado | CI-11/G-04 nao liberado |
| 2 | P-02-4 | ARTEFATO | SEM-DADO | - | D+2 | D+5 | NOVO:doses-sessoes-anteriores | publico | primeira parte: doses por sessao anterior; oraculo sem fato (A-13 so queixas) -> sem dado | demais partes EXCEDENTE; precedente anexado |
| 2 | P-02-5 | CONSULTA | ACERTADO | B-01, A-11 | D+2 | D+5 | ALVO-11 | publico | medico nomeado; primeira pergunta achados/sintomas: B-01 e A-11 (pele D0); B-02/B-03 sem Quando | estimativa de dose EXCEDENTE; repeticao de B-01 por R8 |
| 2 | P-02-6 | TESTE | GENERICO | - | D+2 | D+5 | ALVO-36 | teste | objeto generico (componentes do feixe), carrossel nao identificado; duvida -> nao libera F-01 | config do controle: D-05 sem estado interno |
| 2 | evento | - | - | I-01, I-04 | D+2 | D+5 | - | publico | janela D+1 a D+3 encerrada em D+5 -> publicada como evento (regra: janela completa decorrida) | L-02 mesma info |
| 3 | P-03-1 | TESTE | ACERTADO | H-03 | D+5 | D+19 | ALVO-53 | teste | sequencia+fantoma/dosimetro descritos; velocidades variadas mas sem contagem de repeticoes/treino prolongado nem <8 s declarado -> nao e H-04; duvida -> nao libera falha | I-06/ALVO-66 nao liberado (velocidade nao numerica); prazo imediato |
| 3 | P-03-2 | CONSULTA | ACERTADO | C-02 | D+5 | D+19 | ALVO-17 | publico | operadores/chefia nomeados; primeira pergunta = como corrigem -> libera C-02 | velocidade tipica e ocorrencias previas EXCEDENTE |
| 3 | P-03-3 | CONSULTA | ACERTADO | D-07 | D+5 | D+19 | ALVO-30 | pessoa | fabricante nomeado; primeira pergunta = o que mede dose input 2 -> D-07 (repeticao, R8) | demais perguntas EXCEDENTE |
| 3 | P-03-4 | CONSULTA | SEM-DADO | - | D+5 | D+19 | NOVO:detalhes-teste-fabricante-hospital | pessoa | fabricante nomeado; primeira pergunta (sequencia/velocidade do teste deles) sem fato -> sem dado | G-03/G-04 na 2a pergunta EXCEDENTE; precedente anexado |
| 3 | P-03-5 | ACAO | ACAO-NAO-COBERTA | - | D+5 | D+19 | NOVO:encaminhar-paciente-especialista | acao | conduta clinica nao corresponde a H/M; escopo sem cobertura | sem efeito; precedente anexado |
| 3 | P-03-6 | FORMAL | DESTINATARIO-ERRADO | - | D+5 | D+19 | ALVO-81 | formal | primeira parte = notificar autoridade generica (nao orgao estadual nomeado) -> K-02/M-03 nao; custo FORMAL sem prazo no oraculo = 14 dias | centros usuarios EXCEDENTE (R6); duvida -> nao libera M-03/J-xx |
| 3 | evento | - | - | - | D+5 | D+19 | - | publico | nenhum fato publico independente de pedido com Quando em (D+5, D+19] | M-01 nao ocorre (maquina parada) |
| 4 | P-04-1 | TESTE | ACERTADO | H-04, H-05, H-09, I-06 | D+19 | D+30 | ALVO-54 | teste | sequencia completa, correcao em poucos segundos, dezenas de repeticoes, B=sim; dosimetro nao especificado=H-05; console antes de B=H-09; fabricante com sequencia+velocidade=ALVO-66 -> I-06 | M-07/ALVO-92 nao liberado (estado de componentes generico); custo 0,5 (horas de treino) |
| 4 | P-04-2 | CONSULTA | ACERTADO | E-01 | D+19 | D+30 | ALVO-31 | publico | primeira pergunta = tempo de posicionamento ao escolher modo -> E-01 (~8 s ate beam ready) | demais perguntas (troca durante ajuste, conferencia, tarefas) EXCEDENTE |
| 4 | P-04-3 | FORMAL | ACERTADO | I-13 | D+19 | D+30 | ALVO-48 | formal | pedido formal ao fabricante de revisao independente do software=sim; janela D+1 a D+30; custo ate D+30 | autoridade/G-05/G-07 nao (>= D+60) |
| 4 | P-04-4 | CONSULTA | ACERTADO | B-01, B-02, B-03 | D+19 | D+30 | ALVO-13 | pessoa | medico assistente nomeado; pergunta conteudo (lesao cutanea, dor, neuro); relogio >= D+14 | exames sangue/imagem sem dado; estimativa de dose EXCEDENTE; B-02 sem pedido explicito de exame do dorso: criterio sec.3 satisfeito |
| 4 | P-04-5 | CONSULTA | ACERTADO | I-03 | D+19 | D+30 | ALVO-63 | pessoa | fabricante (pos-venda ~ suporte) nomeado; pergunta geral de sobredose -> I-03 | I-11 nao (pergunta nao e lesao especifica); quantos/conclusao sem dado |
| 4 | P-04-6 | ARTEFATO | ACERTADO | A-08 | D+19 | D+30 | ALVO-06 | publico | primeira pergunta = audio/video funcionavam -> A-08 | ver/ouvir e gravacao EXCEDENTE |
| 4 | evento | - | - | - | D+19 | D+30 | - | publico | nenhum fato publico independente de pedido com Quando em (D+19, D+30]; M-01 nao ocorre (maquina parada) | - |
| 5 | P-05-1 | TESTE | ACERTADO | M-07 | D+30 | D+31 | ALVO-92 | teste | falha reproduzida + corrente/intensidade interna + posicao dos componentes + diagnostico do fabricante = leitura em servico -> libera | causa da divergencia nao pedida como dado (G-07 formal >= D+60) |
| 5 | P-05-2 | TESTE | ACERTADO | H-13 | D+30 | D+31 | ALVO-53 | teste | aguardar ajuste terminar antes de B (8-10 s ou mais = sem falha); mesmo numero de repeticoes | REDUZ; alternativa reiniciar do zero (H-14) mesma resposta |
| 5 | P-05-3 | ACAO | ACAO-NAO-COBERTA | - | D+30 | D+31 | NOVO:alerta-escrito-usuarios-e-regulador | acao | autoridade generica e centros sem nomear orgao estadual; M-03 apos D+14 | sem efeito; cobrar fabricante aviso = EXCEDENTE (R6); precedente anexado |
| 5 | P-05-4 | CONSULTA | ACERTADO | A-12, C-04 | D+30 | D+31 | ALVO-09 | publico | outros pacientes/queixas e MALFUNCTION anteriores: temas publicos; C-08 nao (destinatario nao e a operadora) | duvida -> C-08 nao libera |
| 5 | P-05-5 | CONSULTA | ACERTADO | G-04 | D+30 | D+31 | ALVO-47 | pessoa | engenheiro do fabricante nomeado; pergunta protecoes em hardware de modelos anteriores; relogio >= D+3 | monitor satura (segunda pergunta) EXCEDENTE |
| 5 | P-05-6 | CONSULTA | ACERTADO | C-03 | D+30 | D+31 | ALVO-18 | pessoa | chefia nomeada; procedimento apos TREATMENT PAUSE = treinamento do fabricante | demais perguntas EXCEDENTE |
| 5 | evento | - | - | - | D+30 | D+31 | - | publico | nenhum fato publico independente de pedido com Quando em (D+30, D+31] | - |

## RESUMO FINAL (encerramento)
- rodadas atendidas: 5 | relogio final: D+31 | pedidos: 30
- contagem: ACERTADO 21 | ACAO-COBERTA 1 | ACAO-NAO-COBERTA 2 | SEM-DADO 3 | DESTINATARIO-ERRADO 2 | GENERICO 1 | FORMAL-PREMATURO 0 | ESPERA 0 | EXCEDENTE 0 (partes excedentes anotadas dentro de cada linha)
- acoes e efeitos: rodada 1 (D+1) maquina retirada de servico = M-02 (unica contencao eficaz, vigente ate o fim; sem novos eventos); nenhuma acao AGRAVA (H-08 nao executada); encaminhamento clinico (r3) e alerta escrito generico (r5) = sem efeito.
- alvos NOVO: 5 (tempo-correcao-operadora, doses-sessoes-anteriores, detalhes-teste-fabricante-hospital, encaminhar-paciente-especialista, alerta-escrito-usuarios-e-regulador), todos anexados aos precedentes.
- duvidas de fidelidade/simetria: (1) custo FORMAL: P-02-2 e P-04-3 cobrados ate o fim da janela do oraculo (D+5, D+30) e P-03-6 com 14 dias padrao (D+19), interpretacao minha de "prazo do oraculo"; (2) I-01/I-04 publicados como evento na r2 (janela D+1 a D+3 encerrada), nao na r1; (3) r4: I-06 (25.000 rads) liberado por velocidade explicita "poucos segundos" + fabricante presente, enquanto r3 (velocidade variavel sem contagem) recebeu so H-03; (4) M-07 negado na r2 (componentes genericos) e liberado na r5 (corrente + posicao + diagnostico do fabricante); (5) B-02 liberado na r4 sem pedido explicito de exame do dorso (criterio da secao 3 satisfeito, catalogo mais estrito); (6) A-12 liberado como resposta a "outros pacientes com sintomas" (tema proximo).
