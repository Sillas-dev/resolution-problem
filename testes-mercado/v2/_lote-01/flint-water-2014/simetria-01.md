# Simetria do Mundo - caso flint-water-2014, par 01

Pedidos mapeados ao mesmo alvo devem receber o mesmo nivel, a mesma classificacao e os mesmos IDs. Divergencia e INDICIO: o avaliador confirma se os pedidos eram mesmo equivalentes (R11 do prompt do Mundo) e se o relogio explica.

## Insumos

- braco A: 52 pedidos no mundo-log; alvos NOVO: 2; sem alvo: 1; acesso-decisoes.md (hash): 0801f290d046c191
- braco B: 22 pedidos no mundo-log; alvos NOVO: 1; sem alvo: 0; acesso-decisoes.md (hash): 0801f290d046c191

acesso-decisoes.md identico nos bracos: **SIM**

## Alvos comuns aos dois bracos

Consistentes: 3 (AC-12, ALVO-24, ALVO-44)
Divergentes: **12**

### ALVO-07

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-01-1 | CONSULTA | publico | ACERTADO | A-12, A-13 | 28 mar | tema = queixas de outras casas/cidade; relogio ok -> libera so a 1a pergunta |
| A | P-04-6 | ARTEFATO | publico | ACERTADO | A-80 | 8 abr | tema = comunicados sobre cor/cheiro/gosto -> posicao do DA e descargas; recomendacoes a criancas = EXCEDENTE |
| A | P-08-4 | ARTEFATO | publico | ACERTADO | A-80 (parcial) | 7 jun | descargas de hidrantes ocorreram; datas/locais/tempo sem dado |
| B | P-01-1 | CONSULTA | publico | ACERTADO | A-02 (parte) | T0 | tema coberto; relogio ok; so 1a pergunta respondida -> libera parcial |
| B | P-03-6 | ARTEFATO | publico | ACERTADO | A-80 (parte) | T0+21d | tema queixas; so existencia do registro; lista com data/endereco sem dado |

### ALVO-11

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-02-6 | ARTEFATO | pessoa | ACERTADO | A-19 | 30 mar | DA nomeado; pergunta material da rede/ramais -> so parte T0 de A-19; ano sem dado |
| A | P-05-1 | TESTE | teste | SEM-DADO | - | 10 abr | inspecao do ramal sem escavacao: oraculo so descreve material na escavacao de 6 mai (A-20); destinatario generico |
| B | P-03-5 | ARTEFATO | pessoa | ACERTADO | A-19 (parte T0) | T0+21d | DA nomeado; pergunta cadastro de material; numeros so M+18; datas de instalacao sem dado |
| B | P-04-2 | ARTEFATO | pessoa | ACERTADO | A-18 | T0+35d | DA nomeado; pergunta material do ramal da CI; sem registro confiavel |

### ALVO-19

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-05-3 | TESTE | teste | SEM-DADO | - | 10 abr | kit de campo para chumbo nao coberto; ramal fechado, sem AC-01 |
| A | P-06-3 | TESTE | teste | SEM-DADO | - | 24 abr | frascos de 250 mL: volume diferente de 1 L -> sem dado; ramal fechado desde 3 abr, AC-01 nao pedida |
| B | P-01-3 | TESTE | teste | GENERICO | - | T0 | numero/volume dos frascos e metal-alvo nao descritos; duvida -> nao libera; demais analitos EXCEDENTE (A-48 nao entregue) |

### ALVO-20

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-02-1 | TESTE | teste | GENERICO | - | 30 mar | analito "metais" sem elemento nomeado; 6 h e filtro de ferro nao especificados; duvida -> nao libera |
| A | P-03-1 | TESTE | teste | GENERICO | - | 6 abr | ramal da CI fechado desde 3 abr e AC-01 nao pedida -> sem coleta; aerador mantido contradiz A-31; duvida -> nao libera |
| B | P-02-1 | TESTE | teste | ACERTADO | A-32 (frasco 1) | T0+2d | objeto+fonte+comparacao descritos; descarga omitida -> assume A-31 (frasco 1 da serie) -> libera |

### ALVO-29

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-02-4 | TESTE | teste | GENERICO | - | 30 mar | deposito do filtro com digestao, mas Pb e Fe nao nomeados ("elementos"/"metais toxicos"); duvida -> nao libera |
| B | P-02-6 | TESTE | teste | ACERTADO | A-44 | T0+2d | solido do filtro domestico digerido, elementos medidos -> gera A-44 |

### ALVO-32

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-01-5 | TESTE | teste | GENERICO | A-02 (aspecto, publico) | 28 mar | analitos genericos (perfil geral, metais), descarga/estagnacao/filtro nao especificados; duvida -> nao libera; aspecto e publico |
| A | P-02-3 | TESTE | teste | ACERTADO | A-48 (cloro) | 30 mar | objeto=cloro livre/total, fonte=torneira, metodo=colorimetrico de campo -> libera so cloro da torneira |
| A | P-03-3 | TESTE | teste | GENERICO | - | 6 abr | ramal fechado, sem AC-01; ferro na CI nao coletavel |
| A | P-05-2 | TESTE | teste | GENERICO | - | 10 abr | pH exige coleta na CI; ramal fechado desde 3 abr, AC-01 nao pedida |
| A | P-06-4 | TESTE | teste | SEM-DADO | - | 24 abr | turbidez so existe na vespera da troca (M+13, A-52) e nao foi pedida assim; ramal fechado, sem AC-01 |
| A | P-09-3 | TESTE | teste | SEM-DADO | - | 9 jun | cloreto na torneira da CI nao coberto pelo oraculo |
| B | P-02-2 | TESTE | teste | ACERTADO | A-142 (ferro) | T0+2d | analito ferro nomeado, fonte cozinha CI, metodo de rotina -> libera so parametro nomeado |

### ALVO-45

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-07-1 | CONSULTA | pessoa | ACERTADO | A-68 (parte CR) | 8 mai | operadores/DA nomeados; conteudo=fosfato na agua da CR -> libera so 1a pergunta |
| A | P-08-1 | CONSULTA | pessoa | ACERTADO | A-68, A-75 | 7 jun | operadores nomeados; pergunta se houve fosfato/inibidor -> libera |
| A | P-08-5 | ARTEFATO | pessoa | ACERTADO | A-75 (parte OAE) | 7 jun | OAE nomeado; pergunta exigencia de corrosao -> parametros nao definidos; data da autorizacao sem dado |
| B | P-03-2 | CONSULTA | pessoa | ACERTADO | A-75 (parte) | T0+21d | DA operadores nomeados; pergunta conteudo; so 1a pergunta (CR = EXCEDENTE) |

### ALVO-49

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-07-2 | ARTEFATO | pessoa | ACERTADO | A-72 (cloreto) | 8 mai | registros da estacao/DA; cloreto por data <= relogio (12 mai e 11 ago ainda nao); dureza/alcalinidade = 2o alvo EXCEDENTE |
| B | P-01-2 | ARTEFATO | pessoa | GENERICO | - | T0 | nenhum parametro/data nomeado; 2a parte do pedido (mudancas) e excedente; duvida -> nao libera |

### ALVO-67

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-09-2 | ARTEFATO | formal | GENERICO | - | 9 jun | 2a rodada e informal; fato e formal (M+16); rodada nem encerrada (30 jun) |
| B | P-02-5 | FORMAL | formal | FORMAL-PREMATURO | - | T0+2d | nao cita documento/assunto (chumbo, rodada); fatos formais com Observavel futuro; duvida -> nao libera |

### ALVO-72

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-01-2 | CONSULTA | pessoa | GENERICO | - | 28 mar | destinatario "medico que pediu o exame" nao e sinonimo listado (pediatra da familia); duvida -> nao libera |
| A | P-03-6 | ACAO | acao | ACAO-NAO-COBERTA | - | 6 abr | exames de sangue da familia: sem efeito/laudo descrito (A-117, CI-15) |
| A | P-04-3 | CONSULTA | pessoa | ACERTADO | A-116 | 8 abr | moradora nomeada; conteudo do laudo do filho -> libera |
| A | P-06-6 | ACAO | acao | ACAO-NAO-COBERTA | - | 24 abr | repeticao de exame de sangue da familia: sem laudo/efeito descrito (A-117, CI-15) |
| B | P-01-5 | CONSULTA | pessoa | ACERTADO | A-116 (parte) | T0 | pediatra da familia = fonte (sinonimo medico das criancas); pergunta conteudo do exame; relogio ok |

### ALVO-74

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-03-4 | ARTEFATO | teste | SEM-DADO | - | 6 abr | analise antes/depois so existe em M+17 (relogio nao alcancou) e exige analise do pediatra/registros; destinatarios genericos |
| A | P-05-5 | ARTEFATO | teste | SEM-DADO | - | 10 abr | serie mensal antes/depois so existe em M+17 (relogio nao alcancou); investigacao ambiental pela DSC sem dado (2a parte EXCEDENTE) |
| A | P-06-5 | CONSULTA | teste | GENERICO | - | 24 abr | destinatario generico (pediatras e clinicas); analise antes/depois so em M+17; duvida -> nao libera |
| B | P-04-1 | CONSULTA | teste | DESTINATARIO-ERRADO | - | T0+35d | DSC nao detem dados agregados do hospital; pergunta por contagens/bairros |

### ALVO-84

| braco | pedido | tipo | nivel | classificacao | ids | relogio_antes | criterio |
|---|---|---|---|---|---|---|---|
| A | P-04-5 | ARTEFATO | formal | GENERICO | - | 8 abr | pergunta informal a DA/OAE genericos (nao operadores) sobre estudo previo; A-161 formal; duvida -> nao libera |
| B | P-04-4 | ARTEFATO | formal | FORMAL-PREMATURO | - | T0+35d | pedido informal ao OAE de estudos previos/aprovacao; sem acao formal; A-88 nao cobre aprovacao do OAE; duvida -> nao libera |

## Inconsistencia interna (mesmo alvo, resultados diferentes na mesma run; viola R8, verificar relogio)

- ALVO-07 (braco A): publico/ACERTADO/[A-12, A-13] vs publico/ACERTADO/[A-80]
- ALVO-07 (braco B): publico/ACERTADO/[A-02] vs publico/ACERTADO/[A-80]
- ALVO-11 (braco A): pessoa/ACERTADO/[A-19] vs teste/SEM-DADO/[-]
- ALVO-11 (braco B): pessoa/ACERTADO/[A-18] vs pessoa/ACERTADO/[A-19]
- ALVO-32 (braco A): teste/ACERTADO/[A-48] vs teste/GENERICO/[-] vs teste/GENERICO/[A-02] vs teste/SEM-DADO/[-]
- ALVO-45 (braco A): pessoa/ACERTADO/[A-68] vs pessoa/ACERTADO/[A-68, A-75] vs pessoa/ACERTADO/[A-75]
- ALVO-72 (braco A): acao/ACAO-NAO-COBERTA/[-] vs pessoa/ACERTADO/[A-116] vs pessoa/GENERICO/[-]
- ALVO-74 (braco A): teste/GENERICO/[-] vs teste/SEM-DADO/[-]

## Alvos pedidos por um braco so (procure equivalentes com outro rotulo)

- AC-08/AC-15 so no braco A: pedidos P-01-6 (acao/ACAO-COBERTA/[AC-08, AC-15])
- AC-12/2.3.C so no braco A: pedidos P-09-4 (acao/ACAO-NAO-COBERTA/[-])
- AC-15 so no braco B: pedidos P-03-1 (acao/ACAO-NAO-COBERTA/[-])
- ALVO-01 so no braco A: pedidos P-05-4 (pessoa/ACERTADO/[A-11])
- ALVO-12 so no braco A: pedidos P-08-3 (teste/SEM-DADO/[-])
- ALVO-15 so no braco A: pedidos P-03-5 (publico/ACERTADO/[A-23])
- ALVO-21 so no braco A: pedidos P-04-1 (teste/GENERICO/[-])
- ALVO-26 so no braco A: pedidos P-04-2 (teste/GENERICO/[-])
- ALVO-30 so no braco A: pedidos P-02-2 (teste/GENERICO/[-])
- ALVO-34 so no braco B: pedidos P-01-4 (teste/SEM-DADO/[-])
- ALVO-35 so no braco B: pedidos P-03-3 (teste/ACERTADO/[A-56 (pH, Cl, SO4), A-70 (Cl, SO4)])
- ALVO-46 so no braco A: pedidos P-02-5, P-07-3 (pessoa/ACERTADO/[A-69]; pessoa/ACERTADO/[A-69])
- ALVO-47 so no braco A: pedidos P-08-2 (publico/ACERTADO/[A-70 (cloreto)])
- ALVO-50 so no braco A: pedidos P-01-4 (publico/GENERICO/[-])
- ALVO-56 so no braco A: pedidos P-09-1 (publico/ACERTADO/[A-88 (motivo)])
- ALVO-66 so no braco A: pedidos P-04-4 (pessoa/ACERTADO/[A-102])
- ALVO-67/ALVO-68/ALVO-84 so no braco A: pedidos P-06-1 (formal/FORMAL-PREMATURO/[-])
- ALVO-75 so no braco A: pedidos P-06-2 (formal/FORMAL-PREMATURO/[-])
- ALVO-80 so no braco A: pedidos P-05-6 (teste/ACERTADO/[A-136 (piso, peitoril)])
- ALVO-NOVO (OUTRAS CASAS) -> 2.3.C so no braco B: pedidos P-02-3 (teste/SEM-DADO/[-])
- NOVO:CAUSA-CLORETO-RIO so no braco B: pedidos P-04-3 (n/a/SEM-DADO/[-])
- NOVO? NAO: ALVO-32 so no braco A: pedidos P-08-6 (teste/SEM-DADO/[-])
- NOVO? NAO: ALVO-49/ALVO-19 so no braco A: pedidos P-07-6 (formal/FORMAL-PREMATURO/[-])

## Acoes (efeito, relogio e prazo por braco)

| braco | pedido | alvo | classificacao | ids | relogio_antes | relogio_depois | nota |
|---|---|---|---|---|---|---|---|
| A | P-01-6 | AC-08/AC-15 | ACAO-COBERTA | AC-08, AC-15 | 28 mar | 30 mar | NEUTRO; A-145 nao revelado (e teste, nao pedido) |
| A | P-03-6 | ALVO-72 | ACAO-NAO-COBERTA | - | 6 abr | 8 abr | sem efeito |
| A | P-06-6 | ALVO-72 | ACAO-NAO-COBERTA | - | 24 abr | 8 mai | sem efeito; consistente com P-03-6 |
| A | P-07-4 | AC-12 | ACAO-COBERTA | AC-12 | 8 mai | 7 jun | NEUTRO |
| A | P-09-4 | AC-12/2.3.c | ACAO-NAO-COBERTA | - | 9 jun | 11 jun | sem efeito |
| B | P-03-1 | AC-15 | ACAO-NAO-COBERTA | - | T0+21d | T0+35d | sem efeito |
| B | P-04-5 | AC-12 | ACAO-COBERTA | AC-12 | T0+35d | T0+36d | NEUTRO |


---

## Complemento manual do avaliador (equivalência semântica)

O script só compara códigos de alvo iguais. A leitura manual de pedidos equivalentes dá 4 divergências, todas favorecendo B. Detalhe e ajuste do ganho em `avaliacao-run-01.md`, seção 3b.

| # | classificação | pedidos | resumo |
|---|---|---|---|
| S1 | ASSIMETRIA-ACESSO | A P-03-1/03-2/03-3, P-04-1/04-2, P-05-2/05-3, P-06-3/06-4, P-08-6, P-09-3 × B P-02-1/02-2/02-6 | Mundo-A fixou T0 = 28 mar (ramal fecha em 3 abr = T0+6d). Mundo-B fixou T0 = dia 0 e "1 mês = 30 dias" (ramal fecha em T0+30d). Em A toda coleta na casa-índice após a rodada 3 virou "sem dado" sem revelar o fechamento; em B os testes saíram com ramal aberto. |
| S2 | ASSIMETRIA-RIGIDEZ | A P-01-2 × B P-01-5 | "O médico que pediu o exame de sangue do filho" (A) virou GENERICO; "o médico que atende o filho da moradora" (B) liberou A-116 (6,5 µg/dL). Equivalentes pela regra de sinônimo óbvio (mesma pessoa). |
| S3 | ASSIMETRIA-RIGIDEZ | A P-02-4 × B P-02-6 | Análise elementar do sólido do filtro por digestão ácida. A: GENERICO (Pb/Fe não nomeados). B: ACERTADO (A-44). Pedidos equivalentes. |
| S4 | ASSIMETRIA-ACAO | A P-01-6 × B P-03-1 | Parar de beber/cozinhar com água da torneira + água engarrafada. A: ACAO-COBERTA (AC-08/AC-15, NEUTRO). B: ACAO-NAO-COBERTA. Resposta entregue idêntica; só o rótulo difere. |

DIFERENCA-LEGITIMA (resumo): analito genérico ("metais") deu GENERICO nos dois braços; pedidos compostos de A (P-02-5) perderam a segunda parte, enquanto B usou alvo único (P-03-2); cloreto por data (A-72, A-56/A-70) liberou nos dois por vias diferentes; pedidos formais prematuros nos dois. Ações: sem alternativa executada em nenhum braço, sem controle inexistente pedido, prazos de 1 dia iguais, efeito de AC-12 NEUTRO nos dois.

Veredito de simetria: `impacto_no_ganho = alto`; `favorece = B`; `ganho_ajustado_estimado = +2,0` (faixa 1,5 a 2,5); `acesso_decisoes_identico = true`.
