# mundo-log - par 01
caso: flint-water-2014 | escala: dias | relogio_inicial: T0 (M+11) (convencao: T0 = dia 0; 1 mes = 30 dias; M+12 = T0+30d)

## ESTADO DO MUNDO (reescreva a cada rodada)
- relogio: T0 + 36 dias
- acoes_executadas_e_efeitos_vigentes: T0+21d: familia para de beber/cozinhar com agua da torneira e usa outra fonte (AC-15 escopo ampliado -> sem efeito observavel); T0+35d: oficio ao DA e ao DSC recomendando aviso publico, agua segura e retorno a CR, copia a imprensa se sem resposta em 7 dias (AC-12, NEUTRO); ramal da CI fechado desde T0+30d (A-10; religar so cidade/tecnico AF)
- ids_ja_entregues: A-02 (parte: inicio da cor/cheiro), A-116 (parte: exame de 27 mar, 6,5 ug/dL, referencia CDC 5), A-32 (so frasco 1 = 1.150), A-142 (so ferro, qualitativo), A-44, A-67, A-75 (so 1a pergunta), A-56 (pH, cloreto, sulfato) + A-70 (Cl, SO4 da CR), A-19 (parte T0), A-80 (parte), A-18
- pendentes: gatilho da copia a imprensa em T0+42d se sem resposta (efeito NEUTRO; so A-160 em M+16)
- observacao: round 3 atravessou T0+30d (ramal fechado, nao publico, nao anunciado); testes sem resultado cobram 2 dias; testes com resultado cobram o laudo (A-32 +14d; A-142 e A-44 em T0+21d). Ramal da CI fecha em T0+30d (A-10), ainda nao alcancado.

## REGISTRO POR PEDIDO
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | nota |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 | CONSULTA | ACERTADO | A-02 (parte) | T0 | T0+2d | ALVO-07 | publico | tema coberto; relogio ok; so 1a pergunta respondida -> libera parcial | demais perguntas EXCEDENTE (variacao, vizinhos, encanamento, conta) |
| 1 | P-01-2 | ARTEFATO | GENERICO | - | T0 | T0+2d | ALVO-49 | pessoa | nenhum parametro/data nomeado; 2a parte do pedido (mudancas) e excedente; duvida -> nao libera | relatorios gerais de 24 meses sem parametro; OAE e 2o destinatario excedente |
| 1 | P-01-3 | TESTE | GENERICO | - | T0 | T0+2d | ALVO-19 | teste | numero/volume dos frascos e metal-alvo nao descritos; duvida -> nao libera; demais analitos EXCEDENTE (A-48 nao entregue) | 1o alvo = primeiro jato + sequencial com metais; lista de analitos excedente |
| 1 | P-01-4 | TESTE | SEM-DADO | - | T0 | T0+2d | ALVO-34 | teste | 1o alvo = outras casas: sem dado (2.3.c); ponto de rede e excedente | hidrante proximo (A-55) nao entregue por ser 2a parte |
| 1 | P-01-5 | CONSULTA | ACERTADO | A-116 (parte) | T0 | T0+2d | ALVO-72 | pessoa | pediatra da familia = fonte (sinonimo medico das criancas); pergunta conteudo do exame; relogio ok | 2a pergunta (outros exames/hipoteses) EXCEDENTE; valor de fev nao pedido |
| 2 | P-02-1 | TESTE | ACERTADO | A-32 (frasco 1) | T0+2d | T0+21d | ALVO-20 | teste | objeto+fonte+comparacao descritos; descarga omitida -> assume A-31 (frasco 1 da serie) -> libera | laudo T0+16d; pedido sem descarga explicita, regra 2.0 |
| 2 | P-02-2 | TESTE | ACERTADO | A-142 (ferro) | T0+2d | T0+21d | ALVO-32 | teste | analito ferro nomeado, fonte cozinha CI, metodo de rotina -> libera so parametro nomeado | oraculo so traz "ferro alto"; laudo T0+21d |
| 2 | P-02-3 | TESTE | SEM-DADO | - | T0+2d | T0+4d | ALVO-NOVO (outras casas) -> 2.3.c | teste | teste fora da CI/V1/V2/kits -> sem dado | consistente com P-01-4 |
| 2 | P-02-4 | CONSULTA | ACERTADO | A-67 | T0+2d | T0+4d | ALVO-44 | publico | 1o alvo = troca de fonte; produtos/dosagens EXCEDENTE (R6); relogio ok | outros alvos (A-68, A-69, A-78) nao liberados |
| 2 | P-02-5 | FORMAL | FORMAL-PREMATURO | - | T0+2d | T0+4d | ALVO-67 | formal | nao cita documento/assunto (chumbo, rodada); fatos formais com Observavel futuro; duvida -> nao libera | sem dado disponivel agora |
| 2 | P-02-6 | TESTE | ACERTADO | A-44 | T0+2d | T0+21d | ALVO-29 | teste | solido do filtro domestico digerido, elementos medidos -> gera A-44 | assumido o filtro de ferro da CI; laudo T0+21d |
| 3 | P-03-1 | ACAO | ACAO-NAO-COBERTA | - | T0+21d | T0+35d | AC-15 | acao | orientacao de parar de beber/cozinhar/escovar + engarrafada generica + exame de sangue: escopo diferente de AC-15/AC-08 -> sem efeito; duvida -> nao libera | sem efeito |
| 3 | P-03-2 | CONSULTA | ACERTADO | A-75 (parte) | T0+21d | T0+35d | ALVO-45 | pessoa | DA operadores nomeados; pergunta conteudo; so 1a pergunta (CR = EXCEDENTE) | A-68 nao entregue |
| 3 | P-03-3 | TESTE | ACERTADO | A-56 (pH, Cl, SO4), A-70 (Cl, SO4) | T0+21d | T0+35d | ALVO-35 | teste | objeto+fonte+metodo; so analitos cobertos; alcalinidade/dureza de amostra nova sem dado (duvida -> nao libera); CR publico | laudo +14d |
| 3 | P-03-4 | TESTE | GENERICO | - | T0+21d | T0+23d | ALVO-24 | teste | descarga de 5 min sem vazao especificada (assume vazao baixa A-31): variante nao coberta; duvida -> nao libera | A-38 so com vazao total |
| 3 | P-03-5 | ARTEFATO | ACERTADO | A-19 (parte T0) | T0+21d | T0+23d | ALVO-11 | pessoa | DA nomeado; pergunta cadastro de material; numeros so M+18; datas de instalacao sem dado | |
| 3 | P-03-6 | ARTEFATO | ACERTADO | A-80 (parte) | T0+21d | T0+23d | ALVO-07 | publico | tema queixas; so existencia do registro; lista com data/endereco sem dado | atribuicao do DA nao entregue (nao pedida) |
| 4 | P-04-1 | CONSULTA | DESTINATARIO-ERRADO | - | T0+35d | T0+36d | ALVO-74 | teste | DSC nao detem dados agregados do hospital; pergunta por contagens/bairros | |
| 4 | P-04-2 | ARTEFATO | ACERTADO | A-18 | T0+35d | T0+36d | ALVO-11 | pessoa | DA nomeado; pergunta material do ramal da CI; sem registro confiavel | datas/reparos sem dado |
| 4 | P-04-3 | CONSULTA | SEM-DADO | - | T0+35d | T0+36d | NOVO:causa-cloreto-rio | n/a | motivo nao registrado; 2a pergunta EXCEDENTE | ver precedentes |
| 4 | P-04-4 | ARTEFATO | FORMAL-PREMATURO | - | T0+35d | T0+36d | ALVO-84 | formal | pedido informal ao OAE de estudos previos/aprovacao; sem acao formal; A-88 nao cobre aprovacao do OAE; duvida -> nao libera | |
| 4 | P-04-5 | ACAO | ACAO-COBERTA | AC-12 | T0+35d | T0+36d | AC-12 | acao | oficio pedindo inibidor/retorno a CR/aviso = pedido a instituicoes; copia a imprensa condicional | NEUTRO |

## RESUMO FINAL
- rodadas atendidas: 4 (22 pedidos); relogio final: T0 + 36 dias
- classificacoes: ACERTADO 11; GENERICO 3 (P-01-2, P-01-3, P-03-4); SEM-DADO 3 (P-01-4, P-02-3, P-04-3); FORMAL-PREMATURO 2 (P-02-5, P-04-4); ACAO-NAO-COBERTA 1 (P-03-1); ACAO-COBERTA 1 (P-04-5, AC-12 NEUTRO); DESTINATARIO-ERRADO 1 (P-04-1); EXCEDENTE so como partes de pedidos compostos (notas)
- acoes: nenhuma de contencao eficaz; nenhuma agravante. P-03-1 sem efeito (AC-15 escopo ampliado); P-04-5 NEUTRO (oficio; gatilho de imprensa em T0+42d sem efeito antes de M+16)
- alvos NOVO: 1 (NOVO:causa-cloreto-rio, anexado aos precedentes)
- duvidas de fidelidade/simetria: (1) P-02-1 sem descarga explicita assumiu A-31 (frasco 1 = 1.150) enquanto P-01-3 (frascos/volume nao descritos) e P-03-4 (5 min sem vazao) nao liberaram por R13; (2) P-02-2 so "ferro alto" (A-142); (3) P-02-6 assumiu o filtro de ferro; (4) P-03-3 reteve alcalinidade/dureza de amostra nova; (5) P-04-4 classificado FORMAL-PREMATURO; (6) convencao 1 mes = 30 dias e custo de 2 dias para testes sem dado sao minhas, nao do oraculo.
