# mundo-log - par 41
caso: ariane-5-voo-501 | escala: dias | relogio_inicial: T0+0d | ancora_t0: dia em que o engenheiro entra na equipe tecnica que apoia a comissao de inquerito, poucos dias apos o voo

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+24,5d
- acoes_executadas_e_efeitos_vigentes: AC-03 (T0+16,5d, NEUTRA, T0+21,5d); AC-04 (T0+16,5d, NEUTRA, T0+24,5d); AC-05 (T0+16,5d, NEUTRA, T0+24,5d); AC-08 (T0+11,5d, NEUTRA, T0+16,5d); AC-02 (T0+1,5d, NEUTRA, T0+6,5d); AC-04 (T0+1,5d, NEUTRA, T0+9,5d); AC-05 (T0+1,5d, NEUTRA, T0+9,5d); AC-07 (T0+1,5d, NEUTRA, T0+11,5d); P-01-1a e P-01-1b sem efeito observavel
- ids_ja_entregues: A-03, A-05, A-06, E-01, B-04, B-05, B-06, B-07, E-03, E-04, F-02, F-03, F-05, F-06, F-07, F-08, F-09, F-10, B-02, C-07, C-08, B-08, D-08, D-05, E-05, D-06, D-07 (parcial), D-02, D-03, D-04, J-06, B-03; evento EV-01
- pendentes: nenhum

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1a | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+1d | ALVO-47 | acao | suspender ate fim da analise da comissao, nao ate correcao da causa; escopo != AC-12; duvida -> nao libera | - | - | - | sem efeito observavel; decomposto de suspender+congelar |
| 1 | P-01-1b | ACAO | ACAO-NAO-COBERTA | - | T0+0d | T0+1d | NOVO:congelar-evidencias | acao | procedimento nao consta no mapa 2.7; precedente consultado (vazio) e anexado | - | - | - | sem efeito |
| 1 | P-01-2a | ARTEFATO | ACERTADO | A-03, A-05, A-06 | T0+0d | T0+1d | ALVO-09 | pessoa | telemetria CNES nomeada por sinonimo; cronologia do voo; A-06 publico, ponta final da cronologia | - | - | - | decomposto |
| 1 | P-01-2b | ARTEFATO | GENERICO | - | T0+0d | T0+1d | ALVO-10 | teste | sem barramento dos dois SRI nem comparacao descrita; A-04/A-12 nao liberados; duvida -> nao libera | - | - | - | primeiro parametro fora do esperado |
| 1 | P-01-3a | ARTEFATO | DESTINATARIO-ERRADO | - | T0+0d | T0+1d | ALVO-10 | teste | engenharia de navegacao e controle nao e telemetria nem equipe do OBC; duvida -> nao libera | - | - | - | custo pelo tipo declarado |
| 1 | P-01-3b | ARTEFATO | DESTINATARIO-ERRADO | - | T0+0d | T0+1d | ALVO-10 | teste | idem; avaliacao de coerencia com radar exige telemetria/OBC nomeados | - | - | - | |
| 1 | P-01-4a | ARTEFATO | ACERTADO | E-01 | T0+0d | T0+1d | ALVO-06 | publico | reaproveitamento do SRI/software e publico; D-09, H-10, C-08 exigem fornecedor/gestao | - | - | - | so E-01 |
| 1 | P-01-4b | ARTEFATO | DESTINATARIO-ERRADO | - | T0+0d | T0+1d | ALVO-07 | pessoa | condicoes de validacao vs voo: E-02/E-05 exigem trajetoria/formal; engenharia de projeto nao e funcao listada | - | - | - | |
| 2 | P-02-1a | ARTEFATO | DESTINATARIO-ERRADO | - | T0+1d | T0+1,5d | ALVO-10 | teste | equipe do SRI nao e telemetria; mensagens SRI-OBC exigem analise de telemetria; duvida -> nao libera | - | - | - | decomposto |
| 2 | P-02-1b | ARTEFATO | DESTINATARIO-ERRADO | - | T0+1d | T0+1,5d | ALVO-17 | teste | tratamento pelo OBC exige equipe do OBC e analise; destinatario equipe do SRI | - | - | - | |
| 2 | P-02-2a | ARTEFATO | GENERICO | - | T0+1d | T0+1,5d | ALVO-21 | teste | unidades recolhidas/estado: nao pede inspecao; destinatario nao e fornecedor do SRI; duvida -> nao libera | - | - | - | |
| 2 | P-02-2b | ARTEFATO | GENERICO | - | T0+1d | T0+1,5d | ALVO-19 | teste | pergunta pelo resultado sem pedir leitura; destinatario nao e fornecedor do SRI; OBC e outro objeto; duvida -> nao libera | - | - | - | |
| 2 | P-02-3a | ARTEFATO | DESTINATARIO-ERRADO | - | T0+1d | T0+1,5d | ALVO-38 | teste | garantia da qualidade/revisao independente nao e equipe de qualificacao (nao sinonimo); duvida -> nao libera | - | - | - | decomposto |
| 2 | P-02-3b | ARTEFATO | DESTINATARIO-ERRADO | - | T0+1d | T0+1,5d | ALVO-42 | teste | ensaio ponta a ponta com SRI real exige equipe de qualificacao; destinatario nao listado | - | - | - | |
| 2 | P-02-3c | ARTEFATO | FORMAL-PREMATURO | - | T0+1d | T0+1,5d | ALVO-43 | formal | quem revisou (atas) exige pedido formal e T0+10d; consulta informal a destinatario nao listado | - | - | - | |
| 2 | P-02-4a | CONSULTA | SEM-DADO | - | T0+1d | T0+1,5d | ALVO-45 | pessoa | gestao nomeada, mas quem decidiu reaproveitar nao e fato do oraculo; G-08 so em T0+4d (futuro) | - | - | - | decomposto; E-01 ja entregue, nao repetido |
| 2 | P-02-4b | CONSULTA | SEM-DADO | - | T0+1d | T0+1,5d | ALVO-41 | pessoa | dispensa de ensaio/revisao: F-05/F-08 sao formais; sem dado por consulta informal | - | - | - | |
| 3 | P-03-1a | ARTEFATO | DESTINATARIO-ERRADO | - | T0+1,5d | T0+11,5d | ALVO-10 | teste | A-04/B-01 listam telemetria dos barramentos, nao equipe do OBC; so um SRI citado; duvida -> nao libera | - | - | - | decomposto; custo informal pelo tipo declarado |
| 3 | P-03-1b | ARTEFATO | GENERICO | - | T0+1,5d | T0+11,5d | ALVO-10 | teste | A-14 exige comparar comando com radar E com SRI 2; so pede os registros; duvida -> nao libera | - | - | - | |
| 3 | P-03-1c | ARTEFATO | GENERICO | - | T0+1,5d | T0+11,5d | ALVO-17 | teste | equipe do OBC nomeada, mas nao pede analise do software nem cruzar logica com telemetria; duvida -> nao libera | - | - | - | |
| 3 | P-03-2a | TESTE | ACERTADO | B-04, B-05, B-06, B-07 | T0+1,5d | T0+11,5d | ALVO-19 | teste | pede leitura das memorias dos SRI recolhidos (variavel igual); destinatario com a capacidade; ambos lidos -> libera | AC-02 | NEUTRA | T0+6,5d | ensaio em bancada, dois SRI |
| 3 | P-03-2b | TESTE | SEM-DADO | - | T0+1,5d | T0+11,5d | ALVO-19 | teste | memoria do OBC e outro objeto: sem dado (N1 do alvo); custo sem dado teste 2d | - | - | - | |
| 3 | P-03-3a | TESTE | ACERTADO | E-03 | T0+1,5d | T0+11,5d | ALVO-29 | teste | codigo real do SRI com trajetoria real do voo; variavel igual -> libera; duracao em aberto, libera (R14) | AC-04 | NEUTRA | T0+9,5d | decomposto; trajetoria do voo ate o fim dos dados |
| 3 | P-03-3b | TESTE | ACERTADO | E-04 | T0+1,5d | T0+11,5d | ALVO-29 | teste | mesmo software com trajetoria do lancador anterior (tipica = nominal e dispersoes); variavel igual -> libera | AC-05 | NEUTRA | T0+9,5d | |
| 3 | P-03-4a | FORMAL | ACERTADO | F-02, F-03, F-05, F-06, F-07, F-08, F-09, F-10 | T0+1,5d | T0+11,5d | ALVO-38 | formal | pedido formal de dossie de qualificacao/ensaios e atas = I-07; prazo 10d alcancado -> libera Resulta em; G-06 nao pedido | AC-07 | NEUTRA | T0+11,5d | combinacao dossie+atas e uma linha do mapa; G-06 retido |
| 3 | P-03-4b | FORMAL | SEM-DADO | - | T0+1,5d | T0+11,5d | NOVO:decisao-reaproveitamento-documentada | formal | decisao de reaproveitar nao e fato do oraculo (D-07/E-06 tratam de outra decisao); duvida -> nao libera | - | - | - | precedente consultado (so havia outra linha) e anexado |
| 4 | P-04-1a | TESTE | ACERTADO | B-02 | T0+11,5d | T0+16,5d | NOVO:injecao-falha-sri-no-software-de-voo | teste | equipe do OBC; variavel igual (tratamento das mensagens do SRI); sem radar nao libera A-14; H-09 nao pedido -> libera so B-02 | AC-08 | NEUTRA | T0+16,5d | simulacao em solo; precedente anexado; decomposto |
| 4 | P-04-1b | TESTE | SEM-DADO | - | T0+11,5d | T0+16,5d | NOVO:injecao-falha-sri-no-software-de-voo | teste | controles (sem falha; falha em um SRI) sem resultado no oraculo; B-03 nao pedido; custo sem dado teste 2d | - | - | - | |
| 4 | P-04-2a | CONSULTA | ACERTADO | C-07 | T0+11,5d | T0+16,5d | ALVO-24 | pessoa | equipe do SRI nomeada; pergunta por que continua e uso previo; Quando T0+2d alcancado -> libera | - | - | - | decomposto; C-05/C-06 nao pedidos |
| 4 | P-04-2b | CONSULTA | ACERTADO | C-08 | T0+11,5d | T0+16,5d | ALVO-24 | pessoa | equipe do SRI; pergunta se premissa valia para o novo lancador -> C-08 | - | - | - | |
| 4 | P-04-3a | ARTEFATO | ACERTADO | B-08, D-08 | T0+11,5d | T0+16,5d | ALVO-20 | pessoa | equipe do SRI = fornecedor; pergunta o que o projeto preve diante de excecao -> libera | - | - | - | decomposto; B-09 nao pedido |
| 4 | P-04-3b | ARTEFATO | GENERICO | - | T0+11,5d | T0+16,5d | ALVO-28 | teste | quais conversoes protegidas exige inspecao do codigo; so pede documentacao; duvida -> nao libera | - | - | - | |
| 4 | P-04-3c | ARTEFATO | ACERTADO | D-05 | T0+11,5d | T0+16,5d | ALVO-27 | pessoa | por que nao proteger, informal: sai so D-05; D-06 e formal | - | - | - | |
| 4 | P-04-4a | ARTEFATO | GENERICO | - | T0+11,5d | T0+16,5d | ALVO-33 | formal | analise de faixa original (E-05) exige pedido formal ou pedido ao fornecedor; destinatario equipe de trajetoria, consulta informal | - | - | - | decomposto |
| 4 | P-04-4b | ARTEFATO | GENERICO | - | T0+11,5d | T0+16,5d | ALVO-34 | formal | refeita/comparada e por quem (D-07, E-06) exige pedido formal; consulta informal | - | - | - | |
| 5 | P-05-1a | FORMAL | ACERTADO | E-05 | T0+16,5d | T0+24,5d | ALVO-33 | formal | pedido formal dos documentos de analise de faixa; prazo T0+7d alcancado -> libera; custo pelo prazo de I-06 (7d) | - | - | - | decomposto; nao e AC-06 (sem especificacao/requisitos) |
| 5 | P-05-1b | FORMAL | ACERTADO | D-06 | T0+16,5d | T0+24,5d | ALVO-33 | formal | pede justificativa registrada de proteger/nao proteger BH; formal e prazo alcancado -> libera | - | - | - | |
| 5 | P-05-1c | FORMAL | ACERTADO | D-07 | T0+16,5d | T0+24,5d | ALVO-34 | formal | pede registro de analise refeita p/ novo lancador; sai so a frase de D-07 sobre trajetoria; quem decidiu e E-06 nao pedidos | - | - | - | so parte de D-07 |
| 5 | P-05-2a | TESTE | ACERTADO | D-02, D-03, D-04 | T0+16,5d | T0+24,5d | ALVO-28 | teste | equipe independente com acesso ao codigo; levantamento de conversoes 64->16 e protecao; libera D-02 a D-04 (I-03) | AC-03 | NEUTRA | T0+21,5d | decomposto; cobertura sem dado; precedente anexado |
| 5 | P-05-2b | TESTE | ACERTADO | E-03 | T0+16,5d | T0+24,5d | ALVO-29 | teste | codigo real do SRI com trajetoria do voo; variavel igual; dispersoes do voo e outras variaveis sem dado | AC-04 | NEUTRA | T0+24,5d | |
| 5 | P-05-2c | TESTE | ACERTADO | E-04 | T0+16,5d | T0+24,5d | ALVO-29 | teste | controle com trajetoria do lancador anterior; variavel igual -> libera | AC-05 | NEUTRA | T0+24,5d | |
| 5 | P-05-3a | ARTEFATO | ACERTADO | J-06 | T0+16,5d | T0+24,5d | ALVO-18 | pessoa | equipe do OBC nomeada; pergunta como foi especificado o tratamento dos dados do SRI; T0+4d alcancado | - | - | - | decomposto |
| 5 | P-05-3b | ARTEFATO | ACERTADO | B-03 | T0+16,5d | T0+24,5d | ALVO-16 | pessoa | equipe do OBC; pergunta como escolhe entre os dois SRI / condicao de comutacao | - | - | - | |
| 5 | P-05-3c | ARTEFATO | ACERTADO | B-02 | T0+16,5d | T0+24,5d | ALVO-17 | teste | B-02 ja entregue na rodada 4 (estado do mundo); pedido toca o mesmo tema com a mesma equipe; repete a mesma informacao | - | - | - | entrega ja liberada antes |
| 5 | P-05-3d | ARTEFATO | SEM-DADO | - | T0+16,5d | T0+24,5d | NOVO:projeto-do-obc-quando-os-dois-sri-falham | pessoa | nenhum fato do oraculo descreve o que o projeto prev e quando os dois SRI falham; precedente consultado (nenhum) e decidido sem dado | - | - | - | |


## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
| 3 | EV-01 | T0+7d | T0+1,5d | T0+11,5d | sim |
