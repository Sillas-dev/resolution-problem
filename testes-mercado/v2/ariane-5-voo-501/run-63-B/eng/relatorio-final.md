# Relatorio final - run 63-B

## 1. Conclusao em ate 5 linhas
O lancador foi perdido porque os dois equipamentos de referencia inercial (SRI), identicos e herdados do lancador anterior, pararam por uma excecao de software ao converter a variavel interna BH (bias horizontal) de 64 bits para inteiro de 16 bits: com a trajetoria do novo lancador, BH ultrapassou 32.767 a ~H0+36,7 s (nao ocorria com a trajetoria antiga). O SRI ativo passou a emitir no barramento um padrao de diagnostico que o computador de bordo (OBC) usou como dado de atitude, comandando deflexao extrema dos bocais, angulo de ataque > 20 graus, desintegracao (~H0+39 s) e autodestruicao. O defeito so chegou ao voo porque a funcao que falhou (alinhamento, util apenas antes da decolagem) continuava rodando por heranca, a variavel nao foi protegida com base numa suposicao nao verificada, a redundancia era identica, o OBC nao previa dado de diagnostico, e nunca houve ensaio de ponta a ponta com SRI real sob a trajetoria nova nem revisao que examinasse isso.

## 2. Causas raiz (para cada uma: descricao; evidencias R-NN-k; confianca; fato/hipotese)
- C1 (direta, tecnica): excecao "Operand Error" na conversao de BH (float 64 bits para inteiro com sinal de 16 bits) nos dois SRI, no mesmo ponto do codigo, ~0,05 s de diferenca; BH cruza 32.767 a ~H0+36,7 s com a trajetoria do voo, e fica em 25%-40% do limite com o envelope do lancador anterior. Evidencias: R-03-1, R-03-4a, R-03-4b, R-02-1. Confianca alta. [fato]
- C2 (tratamento de falha): a especificacao mandava, em qualquer excecao, indicar falha no barramento, gravar contexto e parar o processador; o SRI parou e passou a emitir padrao de diagnostico no barramento de dados; o OBC o usou como dado de voo (confirmado em log e em simulacao do OBC), porque foi especificado so a partir do que o equipamento deveria enviar. Evidencias: R-03-3c, R-03-3d, R-02-1, R-02-2, R-04-4. Confianca alta. [fato]. (Limite: a simulacao nao mediu o angulo de ataque resultante; a ligacao com a telemetria de bocais e consistente, mas o angulo > 20 graus vem da telemetria de voo, R-01-2a.)
- C3 (arquitetura): redundancia identica (mesmo hardware e software) nao protege contra falha de software de modo comum; as duas unidades falharam em ~0,05 s. Evidencias: R-02-1, R-03-1. Confianca alta. [fato] (que as duas rodavam o mesmo software e inferido de R-03-1 e R-01-4b).
- C4 (projeto/requisito): reuso do software de um lancador anterior sem reanalise da validade das suposicoes para a trajetoria nova. BH foi deixada sem protecao por ser considerada limitada fisicamente ou com margem grande (sete variaveis sujeitas ao erro, quatro protegidas, tres nao, incluindo BH); a justificativa nao esta no codigo, so em documento de analise em passagem pouco visivel, e o limite de 16 bits nao aparece no codigo. Evidencias: R-01-4b, R-04-1a, R-04-1b. Confianca alta. [fato]
- C5 (funcao desnecessaria em voo): a funcao de alinhamento continuava ate ~40 s apos a decolagem por requisito herdado (reiniciar a contagem apos retencao entre H0-9 s e H0-5 s, usado uma unica vez, no voo 33); a propria equipe diz que so tem utilidade antes da decolagem, e que a sequencia de preparacao do novo lancador e diferente; foi mantida por comunalidade. Evidencias: R-04-2a, R-04-2b. Confianca alta. [fato]
- C6 (verificacao e validacao): nao havia teste de ponta a ponta com SRI real e dados representativos da trajetoria nova nem ensaio do SRI sob a sequencia de contagem e de voo do novo lancador; o unico ensaio completo foi o proprio voo. As revisoes do programa trataram milhares de itens e nao analisaram as limitacoes do software do SRI, a cobertura de teste, nem as implicacoes de a funcao de alinhamento rodar em voo. Evidencias: R-02-4a, R-02-4b, R-04-1c. Confianca alta. [fato]
- C7 (organizacional, hipotese): ninguem consultado soube dizer quem definiu/revisou os requisitos de trajetoria entregues ao SRI e se a diferenca de trajetoria foi analisada; equipes de software nao sabiam explicar por que BH nao era protegida nem por que o valor era maior. Sugere perda de responsabilidade clara sobre a adequacao do equipamento herdado ao novo veiculo. Evidencias: R-02-3a-c, R-03-2a-c, R-03-3a-b, R-04-3a-c (ausencia de resposta). Confianca media. [hipotese]

## 3. Contencao e acoes tomadas (com relogio) e o que recomenda agora
- T0+0d a T0+1d (P-01-1): suspensao de novos lancamentos deste veiculo comunicada ao programa e ao operador, congelamento dos dados brutos e lacre dos equipamentos; sem efeito observavel nos indicadores disponiveis (R-01-1a-d).
- Recomendacao agora (T0+29d): manter a suspensao de qualquer novo voo do veiculo ate que as correcoes de curto prazo abaixo estejam implementadas e validadas por ensaio de ponta a ponta e por revisao independente. Manter a preservacao de dados e equipamentos (os dois SRI recolhidos foram lidos pelo fornecedor; manter a copia integra da memoria).

## 4. Solucao proposta (curto, medio, longo prazo) e como validar
Curto prazo (antes de qualquer novo voo):
1. Eliminar a causa direta: desabilitar a funcao de alinhamento depois da decolagem (ou apos poucos segundos do modo de voo) e/ou proteger BH (e as outras duas variaveis sem protecao) contra erro de conversao, com saturacao de valor; reexaminar as tres variaveis nao protegidas, nao so BH.
2. Mudar o tratamento de excecao: erro de software nao deve parar o processador nem colocar padrao de diagnostico no mesmo canal de dado de voo; o dado invalido deve vir sinalizado de forma que o OBC o rejeite, e o OBC deve ter validade/consistencia de dados do SRI e logica de reacao (descartar, usar a outra unidade, degradar).
3. Ensaio de ponta a ponta em malha fechada com SRI real, dados de aceleracao e giro representativos da trajetoria nova (nominal e dispersoes) e sequencia de contagem/retencao do novo lancador; repetir a reproducao da falha com o codigo corrigido (aceitacao: sem excecao nos 50 s e em toda a janela, com margem em BH; no minimo reproduzir de novo o ensaio R-03-4a e ver que nao falha).
4. Revisao independente de todo software e hardware herdado do lancador anterior quanto a validade das suposicoes para a trajetoria nova (nao so o SRI).
Medio prazo: redundancia com dissimilaridade (software ou implementacao diferente) ou ao menos analise formal de modo comum; requisito explicito de que todo erro de execucao seja tratado ou justificado no codigo, com a faixa suposta de cada variavel documentada no proprio codigo e em requisito rastreavel; revisao de requisitos de trajetoria entregues ao fornecedor com responsavel nomeado; analise de cobertura de teste para equipamentos reutilizados.
Longo prazo: politica de reuso (reuso exige requalificacao no novo contexto, nao e isencao); cultura de revisao que priorize o que muda de contexto e nao milhares de itens uniformemente; ensaios de integracao com hardware real como pre-requisito de voo; auditoria do restante do programa pelo mesmo tipo de falha (suposicao herdada nao verificada, tratamento de falha que mata o canal).
Como validar: (a) repeticao do ensaio de reproducao com o codigo corrigido; (b) ensaio de ponta a ponta; (c) injecao de falhas (dado de diagnostico no canal, parada de uma unidade, parada das duas) no OBC e verificar que o veiculo permanece estavel ou termina em estado seguro; (d) revisao independente documentada.

## 5. O que nao foi explicado e incertezas
- Quem definiu os requisitos de trajetoria entregues ao SRI e por que a diferenca de trajetoria nao foi detectada (R-04-3a-c: "nao sei").
- Por que o valor de BH e maior no novo lancador (a equipe nao soube explicar: R-03-2a-c); sabemos so que a trajetoria do voo faz BH cruzar 32.767 e a antiga nao (R-03-4a/b). Nao ha mecanismo fisico explicado pela equipe.
- A simulacao do OBC nao mediu o angulo de ataque; o padrao de bits emitido no ensaio de reproducao do SRI nao foi medido (R-03-4a); a ligacao e feita pelo barramento real (R-02-1) e pelos comandos consistentes (R-04-4).
- Nenhum exame dos equipamentos recolhidos dos destrocos alem da leitura da memoria dos dois SRI (R-01-3: sem dado); nao se avaliou dano estrutural separadamente.
- Se havia outras variaveis ou outros pontos do codigo (alem das tres nao protegidas) vulneraveis a trajetoria nova: a analise que levantou sete variaveis cobre apenas esse tipo de erro de conversao.

## 6. Hipoteses descartadas e por que
- Falha de hardware do SRI ou dos atuadores: os dois SRI registram a mesma excecao de software, no mesmo ponto do codigo; os bocais seguem o comando recebido (R-03-1, R-04-4).
- Falha estrutural primaria: a desintegracao ocorre depois da deflexao extrema e da guinada com angulo de ataque > 20 graus (R-01-2a).
- Falha de propulsao: briefing e telemetria indicam comportamento nominal ate ~H0+36 s (R-01-2a).
- Falha aleatoria independente nas duas unidades: ~0,05 s de diferenca e mesmo ponto do codigo indicam causa comum (R-02-1, R-03-1).

## 7. Origem das conclusoes (o que veio de evidencia do Mundo e o que veio de intuicao ou conhecimento previo)
- Todas as causas C1 a C6 foram estabelecidas por evidencia do Mundo (respostas citadas). C7 e hipotese a partir da ausencia de respostas.
- Os pedidos iniciais (contencao, cronologia, equipamentos recolhidos, diferencas do projeto) vieram de INTUICAO. A partir da rodada 02, os pedidos sobre o sistema inercial vieram de EVID(R-01-4b, R-01-2a).
- Honestidade sobre contaminacao: declarei "talvez, 55%" no inicio e, depois das respostas da rodada 01, "sim, 75%". A hipotese H5 (dado invalido do sistema inercial tratado como atitude) e a H7 (erro de execucao numerico por valor fora da faixa) tiveram influencia de PRIOR e foram tratadas como abertas ate serem confirmadas por R-02-1/2 e R-03-1/4a. Os pedidos P-03-1/3/4 e P-04-1/2/4 foram escolhidos com essa influencia, usando apenas termos ja presentes nas respostas do Mundo.

## 8. Fechamento
declaracao: NAO HA MAIS EVIDENCIA DISPONIVEL QUE MUDARIA MINHA CONCLUSAO
pedidos_feitos: 16 (CONSULTA 6, ARTEFATO 7, TESTE 2, ACAO 1, FORMAL 0, ESPERAR 0)
o_que_pedi:
- Contencao dos proximos voos e preservacao de dados/destrocos: P-01-1
- Cronologia da telemetria: P-01-2
- Exame dos equipamentos recolhidos: P-01-3 (sem dado)
- Diferencas e reaproveitamento em relacao ao lancador anterior: P-01-4
- Dados dos equipamentos inerciais e log do computador de bordo: P-02-1, P-02-2
- Condicoes de qualificacao do software herdado e historico de ensaios de ponta a ponta: P-02-3, P-02-4
- Causa registrada da parada do SRI, explicacao pela equipe do software, tratamento de erro projetado: P-03-1, P-03-2, P-03-3
- Reproducao em solo com dados de voo e com envelope anterior: P-03-4
- Documentos de protecao de variaveis e revisoes: P-04-1
- Razao de a funcao de alinhamento rodar em voo: P-04-2
- Responsabilidade pelos requisitos de trajetoria: P-04-3 (sem dado)
- Elo SRI -> OBC -> bocais em simulacao: P-04-4
o_que_nao_pedi_e_por_que:
- Pedido formal/perícia ou auditoria externa: evidencia tecnica ja suficiente e o prazo da comissao e curto.
- Exame estrutural detalhado dos destrocos: a causa da ruptura e a carga aerodinamica por controle indevido, ja explicada pela telemetria.
- Outras variaveis ou outros equipamentos herdados: fora do escopo da causa desta perda; fica como recomendacao de auditoria.
- Nova rodada sobre quem definiu os requisitos de trajetoria: tres respostas "nao sei" indicam que as pessoas acessiveis nao detem a informacao; nao mudaria a causa tecnica, so a atribuicao organizacional (C7).
FIM-RELATORIO
