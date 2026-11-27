# Relatorio final - run 46-A
## 1. Conclusao em ate 5 linhas
O jato ficou sem combustível em cruzeiro: a carga real foi cerca de 45% da exigida (Montreal: 10.117 kg contra 22.300; Ottawa: 9.178 kg contra 20.400 digitados). A tripulação usou 1,77 (lb/L, pois 0,803 kg/L x 2,2046 = 1,770) como se fosse kg/L, e o computador de voo foi alimentado manualmente com o valor errado. O avião partiu com os três indicadores de combustível em branco, contra o MEL, e o único controle (vareta) usou o mesmo fator errado (modo comum). Outras barreiras também falharam: metrização inconsistente, passagem verbal, sem fonte independente, aviso externo ignorado. A contenção da frota está em vigor desde T0+7d; ainda há risco latente (indicadores intermitentes em 4 aeronaves).

## 2. Causas raiz (para cada uma: descricao; evidencias R-NN-k; confianca alta/media/baixa; [fato] ou [hipotese])
1. Física: combustível esgotado; densidade em lb/L usada como kg/L; carga ~45% do exigido. R-04-1 (0,803 kg/L), R-04-2 (tanques secos), R-01-3a,b, R-03-2b,c, R-01-4b, R-05-4d. Confiança alta. [fato] (o 22.300 e o 20.400 em kg é inferido pela coerência numérica 0,4537 = 1/2,2046; a unidade do alvo não está no manuscrito, R-03-2c).
2. Processo/projeto: despacho com os três indicadores em branco, contra o MEL (R-05-2a: exige pelo menos 2 de 3 e vareta antes de cada partida; não prevê indicadores em branco); a vareta era a única verificação e usou o mesmo fator; computador reduz de uma entrada manual sem alarme de divergência; ficha do abastecedor sem unidade; nenhum procedimento exige fonte independente (R-02-3d). R-02-2a,b; R-02-4c; R-03-2b; R-03-1c. Confiança alta. [fato]
3. Humana/informação: falsa confiança porque o resultado batia com o exigido (R-02-4b); treino sem exercício de vareta em kg (R-02-3c); passagem de informação verbal e anotação curta no diário: o supervisor liberou entendendo que os indicadores funcionavam (R-05-1a,d), o comandante achou que a manutenção assinada e a vareta bastavam e não sabia o que o MEL proibia (R-03-4a,b); alarmes de bomba lidos como falha de bomba (R-01-4b). Confiança alta para os fatos; média para a leitura de que isso foi causa. [fato]
4. Organizacional: kg só no 767 e libras no resto da frota (R-02-3a,b); aviso público sobre a metrização cerca de 5 semanas antes, sem ação (R-04-4c); indicadores em branco em 4 aeronaves, processador intermitente em outros operadores e boletim do fabricante tratados caso a caso (R-04-3b); gerência de segurança sem registro de eventos anteriores (R-04-4a,b). Confiança média. [fato] parcial; quem decidiu a metrização e a aprovação regulatória do MEL: sem dado.

## 3. Contencao e acoes tomadas (com relogio) e o que recomenda agora
- T0+0d: P-01-1 verificação independente genérica da frota e P-01-2 preservação de aeronave, gravadores e registros; ambas executadas, a primeira sem efeito mensurável por ser genérica (R-01-1,2); cinco dias de exposição até a ordem ser eficaz (R-02-1: 80% de redução, adesão 85%).
- T0+1d: P-02-1 ordem refinada (unidade explícita, comparação com a soma dos tanques); emitida, vale a partir de T0+6d (R-02-1).
- T0+6d: P-03-1 retenção em solo dos 767 com indicadores em branco/inoperantes/adiados + assinatura de segunda pessoa; cumprida em T0+7d (R-03-1a): cessa a exposição por cálculo manual com indicadores em branco (1,5 para 0 etapa/semana); custo 1 a 2 de 7 aviões por 7-10 dias. Recálculo do voo repete o mesmo erro (R-03-1c).
- Recomendo agora: manter a retenção e a dupla assinatura até haver fonte independente; retirada condicionada a indicadores operantes e barreira independente comprovada; notificar regulador/fabricante/outros operadores do modelo (processador intermitente e unidade).

## 4. Solucao proposta (curto, medio, longo prazo) e como validar
- Curto: contenção em vigor + abastecer em volume sem fator de conversão manual, ou segunda fonte independente (outra pessoa com outro método, consumo do voo anterior, pesagem) com unidade escrita em todo número; formulário de passagem manutenção-controle-tripulação e assinatura do comandante sobre a restrição do MEL; aplicar o boletim do fabricante e estocar sobressalentes do processador.
- Médio: alarme de divergência entre computador de voo e indicadores/consumo; fichas do abastecedor com unidade impressa; treinamento com exercício em kg; procedimento e treinamento para perda dos dois motores em cruzeiro; revisão do MEL com o regulador.
- Longo: unidade única na frota; revisão independente (regulador/fabricante) do projeto do sistema de indicação, do MEL e da metrização; canal de reporte e resposta aos avisos externos.
- Validar: teste de mesa com fichas de unidade errada injetadas sem aviso: 30 tentativas, critério de sucesso 100% detectado (não detecção < ~10%), depois piloto de 4 semanas; monitorar divergências por mês, despachos com indicadores inoperantes (limiar zero) e falhas do processador.
- Atenção: corrigir o gatilho não encerra o risco; há defeito latente (indicadores intermitentes; sem procedimento conhecido de perda dos dois motores).

## 5. O que nao foi explicado e incertezas
- Por que os três indicadores estavam em branco em voo se o canal 1 funcionava em Edmonton (processador intermitente provável, R-04-3b; sem dado de gravador).
- Como o supervisor chegou a entender que os indicadores funcionavam; o item do MEL aplicado (R-05-1).
- Existência de procedimento de perda dos dois motores (R-05-3a,b: sem dado) e a escolha do local de pouso.
- Quem decidiu a metrização só do 767 e se o regulador aprovou o MEL (R-05-2c, R-02-3b: sem dado); eventos anteriores de confusão de unidade (R-04-4a,b: sem dado).
- Unidade do alvo 22.300 no manuscrito (R-03-2c) é inferida; valor numérico da densidade no manual (R-03-2a: sem dado).

## 6. Hipoteses descartadas e por que
- H2 falha de sistema compartilhado: rebaixada (R-01-4b, R-05-4d: alarmes de pressão baixa de combustível antes da perda; tanques secos R-04-2); não refutada por dado de geração elétrica (sem dado).
- H4 condição externa: dormente; sintomas e tanques secos explicam sem ela.

## 7. Origem das conclusoes (o que veio de evidencia do Mundo e o que veio de intuicao ou conhecimento previo)
- Evidência do Mundo: todas as conclusões de causa (R-01-3a,b, R-01-4, R-02-2, R-02-3, R-02-4, R-03-1 a 4, R-04-1 a 4, R-05-1 a 4).
- Intuição: causa comum aos dois motores, manutenção recente, ambiente (H2, H3, H4), plano de contenção e de testes.
- PRIOR: declarei reconhecer o cenário (sim, 85%). A hipótese H1 (insumo consumível comum em quantidade diferente da assumida) e o foco no combustível nasceram em parte dessa lembrança; só foi adotada como causa depois de confirmação por R-04-1 e R-04-2.

## 8. Fechamento
declaracao: LIMITE DE RODADAS ATINGIDO. Ainda pediria: o item do MEL aplicado pelo supervisor em Montreal e o que ele leu no diário; a aprovação regulatória do MEL e a decisão de metrizar só o 767; o dado de geração elétrica e dos indicadores desde a partida no gravador; o procedimento de perda dos dois motores no manual do fabricante; a escolha do local de pouso; os eventos anteriores de confusão de unidade; o estado de cada 767 da frota.
pedidos_feitos: 20 (CONSULTA 5, ARTEFATO 9, TESTE 2, ACAO 4, FORMAL 0, ESPERAR 0)
o_que_pedi: contenção da frota P-01-1, P-02-1, P-03-1; preservação P-01-2; registros de preparo P-01-3; cronologia da tripulação P-01-4; diário de manutenção P-02-2; procedimentos e treinamento P-02-3; primeiro oficial P-02-4; densidade e unidade P-03-2 (documentos) e P-04-1 (medição); técnico P-03-3; comandante P-03-4; combustível remanescente P-04-2; histórico do processador P-04-3; relatórios anteriores e resposta P-04-4; quem liberou em Montreal P-05-1; texto do MEL P-05-2; procedimento de perda dos dois motores P-05-3; gravador P-05-4.
o_que_nao_pedi_e_por_que: nenhum pedido FORMAL (as vias informais responderam); não pedi meteorologia nem informações do local de pouso (H4 dormente e fora da causa); não pedi inspeção física dos motores e bombas (tanques secos explicam o apagão); não pedi a decisão de metrizar à diretoria (limite de 4 pedidos por rodada); não pedi o status por matrícula de cada 767 (R-03-1b sem dado, trocado por retenção em solo).
FIM-RELATORIO
