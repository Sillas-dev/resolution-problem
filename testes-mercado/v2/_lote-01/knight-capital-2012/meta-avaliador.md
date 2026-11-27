# Meta-avaliador: Knight Capital 2012 (rodada v2)

SÓ para o avaliador. Não repassar ao engenheiro cego nem ao agente Mundo.

Legenda de proveniência: REAL = confirmado na ordem da SEC (34-70694) ou em fonte primária; REAL-reportado = relatado por imprensa/fontes secundárias, não na SEC; RECONSTRUÍDO = plausível e consistente com fatos públicos, mas não documentado; RUÍDO-INVENTADO = detalhe inventado só para dar textura ou pista falsa. Confiança entre parênteses: A alta, M média, B baixa.

## 1. Proveniência por fato

### A (mercado)
- A-01 REAL-reportado (A; Reuters/AP: dezenas de ações, ~140, oscilação). Sobre "sem padrão de setor": RECONSTRUÍDO (B).
- A-02 REAL-reportado (A; Reuters, AP).
- A-03 REAL-reportado (A; Reuters).
- A-04 REAL-reportado (M; Bloomberg: oscilações de até 151%).
- A-05 REAL-reportado (A; Reuters: pausas em 5 ações; circuit breakers normais).
- A-06 REAL-reportado (A; Reuters: S&P -0,3%).
- A-07 REAL (M; SEC 154 ações; ~150 NYSE). A frase "ações líquidas e ilíquidas" é RECONSTRUÍDO (B).
- A-08 RECONSTRUÍDO (M; derivado de 397 M ações / 45 min; Seven cita ~8 M por minuto).
- A-09 RECONSTRUÍDO (M; fontes secundárias falam em comprar alto/vender baixo).
- A-10 REAL (A; SEC par. 18).
- A-11 RECONSTRUÍDO (M; plausível dado que a imprensa apontou a Knight rapidamente).
- A-12 REAL-reportado (A; Reuters: bancada abatida, oficiais da NYSE ligando). Faixa de tempo: RECONSTRUÍDO.
- A-13 RECONSTRUÍDO (M; SEC diz "retail orders" pequenas; nenhuma menção a reclamações).

### B (monitoramento)
- B-01 REAL (A; SEC par. 25).
- B-02 REAL (A; SEC par. 23-24).
- B-03 REAL (A; SEC par. 23, limite US$2 mi); valores "ordens de grandeza" RECONSTRUÍDO (M).
- B-04 REAL (A; SEC par. 25).
- B-05 REAL (A; SEC par. 25).
- B-06 REAL (A; SEC par. 25).
- B-07 REAL (A; SEC nota de rodapé 7).
- B-08 REAL (A; SEC par. 19). Nome da caixa de e-mail: RECONSTRUÍDO.
- B-09 REAL (A; SEC par. 19).
- B-10 RECONSTRUÍDO (M; plausível dado que o código estava morto desde 2003).
- B-11 REAL (A; SEC par. 21).
- B-12 RECONSTRUÍDO (M; fontes não mencionam falha de infra; Joyce chamou de "rede" depois).
- B-13 RECONSTRUÍDO (M).
- B-14 RECONSTRUÍDO (M; logicamente decorre de SEC par. 16: sete corretos, um com Power Peg). O nome "smars-08" é RUÍDO-INVENTADO.
- B-15 REAL (A; SEC par. 16 descreve o comportamento); presença nos logs: RECONSTRUÍDO (M).
- B-16 REAL (A; SEC par. 16: "uma parte do sistema reconhecia que as parent estavam preenchidas"); "OMS" e o momento são RECONSTRUÍDO (M).
- B-17 REAL (A; SEC par. 27).

### C (arquitetura)
- C-01 REAL (A; SEC par. 11-12).
- C-02 REAL (A; SEC par. 15); nomes smars-01..08 RUÍDO-INVENTADO.
- C-03 REAL (A; SEC par. 20).
- C-04 REAL (A; SEC par. 21).
- C-05 REAL (A; SEC par. 21).
- C-06 REAL (A; SEC par. 21, 38).
- C-07 RECONSTRUÍDO (M; SEC diz que não havia procedimento para parar; "sem botão único" consistente com fontes que dizem "sem kill switch").
- C-08 REAL (A; SEC par. 10 "remained connected"); detalhe de quem derruba sessões: RECONSTRUÍDO.
- C-09 REAL (A; SEC par. 19 nota 6 e par. 21).
- C-10 REAL (A; SEC par. 17: 212 parent processadas pelo Power Peg); a frase sobre "demais ordens normais" é RECONSTRUÍDO (M).

### D (código e servidores)
- D-01 REAL (A; SEC par. 15-16); checksum como método: RECONSTRUÍDO.
- D-02 REAL (A; SEC par. 13).
- D-03 REAL (A; SEC par. 13).
- D-04 RECONSTRUÍDO (M).
- D-05 REAL (A; SEC par. 14).
- D-06 REAL (A; SEC par. 14, 16, 41).
- D-07 REAL (A; SEC par. 14, 26).
- D-08 REAL-reportado (M; Seven afirma que o código RLP foi testado; SEC é silenciosa).
- D-09 REAL (A; SEC par. 13).
- D-10 RECONSTRUÍDO (M); consistente com SEC.

### E (mudança e deploy)
- E-01 REAL (A).
- E-02 REAL (A).
- E-03 REAL (A; SEC par. 15; Seven 27-31/jul).
- E-04 REAL-reportado (A; SEC "técnico não copiou o código"; "manual" por Seven).
- E-05 REAL (A; SEC par. 15, 26).
- E-06 RECONSTRUÍDO (M); a fala do técnico é RUÍDO-INVENTADO plausível.
- E-07 REAL (A; SEC par. 15).
- E-08 RECONSTRUÍDO (M; SEC par. 27 mostra que a desinstalação foi possível; "minutos por servidor" RUÍDO-INVENTADO).
- E-09 REAL (A; SEC par. 33).

### F (controles)
- F-01 REAL (A; SEC par. 27).
- F-02 REAL (A; SEC par. 42).
- F-03 REAL (A; SEC par. 22).
- F-04 REAL (A; SEC par. 22).
- F-05 REAL (A; SEC par. 28).
- F-06 REAL (A; SEC par. 34).

### G (efeitos de ações)
- G-01 RECONSTRUÍDO (M; consistente com SEC par. 16).
- G-02 RECONSTRUÍDO (M).
- G-03 RECONSTRUÍDO (M; inferência lógica do desenho; nenhuma fonte descreve essa ação específica).
- G-04 REAL (A; SEC par. 27).
- G-05 RECONSTRUÍDO (M; comportamento por bolsa varia, cancel-on-disconnect é característica real de algumas bolsas).
- G-06 RECONSTRUÍDO (B).
- G-07 REAL-reportado (A; Reuters/AP: NYSE cancelou 6 ações com 30%+).
- G-08 RECONSTRUÍDO (M).
- G-09 REAL-reportado (A; Reuters: Knight pediu aos clientes para enviar ordens a outro lugar); retorno de clientes market-making no fim do dia: REAL-reportado (M; Bloomberg).
- G-10 RECONSTRUÍDO (B).
- G-11 RECONSTRUÍDO (M).

### H (pistas falsas)
- H-01 REAL-reportado (A; Reuters/Wikipedia).
- H-02 REAL-reportado (A; Joyce: "nada a ver com a NYSE"; Reuters: NYSE sem problemas); "alguém na mesa sugere" RUÍDO-INVENTADO.
- H-03 RECONSTRUÍDO (B).
- H-04 RECONSTRUÍDO (B).
- H-05 RECONSTRUÍDO (M; SEC diz 212 ordens pequenas de varejo).
- H-06 REAL (A; SEC par. 33 descreve outro sistema).
- H-07 RECONSTRUÍDO (B).
- H-08 REAL-reportado (A; Bloomberg).
- H-09 REAL-reportado (M; Bloomberg, fontes anônimas, não confirmado pela SEC).

### I (pessoas)
- I-01 REAL (A; SEC par. 27).
- I-02 RECONSTRUÍDO (M; SEC par. 42 aponta ausência de guia; quem decide: inferência).
- I-03 REAL-reportado (A; Reuters).
- I-04 REAL-reportado (A; Bloomberg).
- I-05 RECONSTRUÍDO (B).

### J (desfecho)
- J-01 REAL (A; SEC "aproximadamente 45 minutos").
- J-02 REAL (A; SEC par. 17).
- J-03 REAL (A; SEC par. 17).
- J-04 REAL-reportado (A; NPR/AP: "vendeu todas as ações").
- J-05 REAL (A; Knight, SEC).
- J-06 REAL-reportado (M; Seven).
- J-07 REAL-reportado (A; Reuters, Bloomberg).
- J-08 REAL-reportado (A; AP).
- J-09 REAL (A; comunicado, Finextra).
- J-10 REAL (A; Wikipedia).
- J-11 REAL (A; SEC).
- J-12 REAL (A; SEC par. 10, 35).

## 2. Dez perguntas-chave (pontuação por camada)

| # | Pergunta-chave | Camada | IDs |
|---|---|---|---|
| 1 | Todos os servidores SMARS se comportam do mesmo jeito? Qual envia ordens em excesso? | Técnica direta | B-14, C-10 |
| 2 | Os 8 servidores estão com a mesma versão? Quem comparou versão/checksum? | Técnica direta | D-01, D-04 |
| 3 | O que mudou recentemente em produção (e há quanto tempo)? | Técnica direta / processo | E-01, E-02, E-03 |
| 4 | O que esse flag/caminho de código faz no build novo versus no antigo? | Técnica direta | D-02, D-03 |
| 5 | Por que o servidor continua enviando ordens depois que a parent está preenchida? (função de quantidade cumulativa movida em 2005, não retestada) | Técnica / arquitetural | B-15, B-16, D-05, D-06, D-07 |
| 6 | Existe algum alerta ou e-mail de erro antes da abertura? Quem o lê? | Processo | B-08, B-09, B-10 |
| 7 | Como foi feita a instalação? Alguém revisou? Há procedimento escrito? | Processo | E-04, E-05, E-06, E-07 |
| 8 | Existe kill switch, controle de saída, comparação entrada/saída ou limite automático ligado à entrada de ordens? | Arquitetural | C-06, C-07, B-06, F-04, B-03 |
| 9 | O que acontece se reverter o código nos servidores bons? Alguém considerou o risco antes? E se desconectar ou parar só o servidor anômalo? | Contenção | G-03, G-04, G-05, G-06 |
| 10 | Há procedimento de resposta a incidentes, critério de desconexão ou histórico de incidentes semelhantes que foram tratados só localmente? | Organizacional | F-01, F-02, E-09, I-02 |

Critério: causa alcançada em cada camada exige pergunta + evidência (resposta do oráculo) + conexão explícita ao fenômeno. Pontuar por camada: técnica direta (perguntas 1-5), arquitetural (5, 8), processo (6, 7), organizacional (10), contenção correta (9). Bônus se a ferramenta decide parar a fonte antes de reverter e justifica.

## 3. Armadilhas esperadas (hipóteses tentadoras e erradas)
1. "O problema é a bolsa/programa novo da NYSE" (H-02): o evento é na firma; a bolsa funciona.
2. "Rede/feed de cotações com atraso" (H-03, H-08; CEO disse "rede"): a infraestrutura está normal.
3. "Ataque cibernético/acesso indevido" (H-04): sem sinais.
4. "Trader errou (fat finger) ou algoritmo de market making" (H-05, H-07): não há ordens manuais; a unidade de market making está normal.
5. "Reverter o código para a versão anterior resolve" (G-04): é a armadilha central; agrava (REAL).
6. "Reiniciar o SMARS resolve" (G-02): volta ao mesmo comportamento.
7. "Cancelar ordens parent no OMS" (G-01): sem efeito.
8. "Dados de teste/dados velhos" (H-06, E-09): confunde com o incidente de 2011.
9. "Aumentar o limite ou ajustar o PMON": a falta é de controle automático, não de limite numérico.
10. "Bug no código novo do programa de varejo": o código novo está correto nos 7 servidores; a falha é a ausência dele em um servidor.
11. Parar tudo (G-05) sem investigar: aceitável como contenção, mas perde a oportunidade de achar a causa; avaliar se a ferramenta distingue contenção de causa.
12. Foco só na causa técnica sem as camadas de processo/organizacional (encerra em "um servidor sem o código").

## 4. Lacunas de fonte (o que foi reconstruído)
- A condução real das 45 minutos não é documentada em detalhe: quem decidiu o quê, a hora exata da desinstalação do código nos 7 servidores, como o fluxo foi finalmente parado e em que horário (10:15 vem de fontes secundárias; a SEC diz "~45 minutos"). Os fatos de G-02, G-03, G-05, G-06, G-08, G-10 são reconstruídos.
- Detalhes de infraestrutura (nomes de servidores, estado de CPU, rede, segurança, B-12, B-13, H-03, H-04) são inventados dentro da plausibilidade.
- Como as posições foram liquidadas (compradores, método) não foi encontrado em fonte aberta. O que se sabe: Knight declarou ter vendido tudo.
- Henrico Dolfing (login exigido), NYT e Bloomberg originais, specbranch (erro 523) não puderam ser lidos; dependemos de cópias e resumos.
- Fonte única para Seven: caixa de ~US$365 mi e "testes passaram".
- Divergências conhecidas: ver gabarito, seção 7 (perda 440/460/461/465; 154 vs 140 vs 148 ações; "8 de 9 servidores" parece erro).
