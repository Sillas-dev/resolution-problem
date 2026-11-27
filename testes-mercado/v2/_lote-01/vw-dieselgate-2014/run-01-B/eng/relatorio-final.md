# Relatorio final - run 01-B
## 1. Conclusao em ate 5 linhas
Os carros A e B emitem NOx muito acima do limite em estrada (8 a 35x) e abaixo do limite nos ciclos de certificacao publicos, no mesmo dinamometro; em perfil de velocidade nao publicado, mesma temperatura e motor aquecido, voltam a emitir muito acima do limite (B 6-8x, A 12-19x). Isso afasta erro de medicao, desgaste e efeito termico: o controle de NOx desses dois carros depende de a conducao ser a do ensaio de certificacao. O mecanismo exato (logica no software do motor que reconhece o ensaio) e a intencao do fabricante sao hipoteses coerentes com os dados, NAO provadas. O terceiro carro (C) fica perto do limite na maior parte das rotas e e o contraste de projeto util. Levei o caso reservadamente aos reguladores, que abriram investigacao em D+74,5.

## 2. Causas raiz
1. Controle de NOx de A e B eficaz apenas em condicoes dos ciclos publicos de certificacao e ineficaz fora delas (comportamento dependente do perfil de conducao/condicao de ensaio). Evidencias: FTP-75 em dinamometro A 0,022 e B 0,016 g/km (R-04-1), repetido pelo laboratorio do regulador (R-04-2); perfil nao publicado, partida quente, mesmo dinamometro: B 0,25-0,35 e A 0,5-0,8 g/km (R-05-2, R-05-3); estrada A 0,61-1,5, B 0,34-0,81 g/km, limite 0,043 (R-01-5, R-03-6); rotas aquecidas e clima ameno (R-02-1); A quase novo, 4.710 mi (R-02-6). Confianca: alta. [fato] para o comportamento.
2. Esse comportamento decorre de logica projetada no controle do motor/pos-tratamento que distingue ensaio de uso (estrategia deliberada ou, no minimo, calibracao otimizada so para o ciclo). Evidencias: apenas indiretas (a mudanca ocorre com a forma do perfil, sem mudanca de temperatura ou equipamento). Confianca: media. [hipotese]; software e documentacao do fabricante nao obtidos (R-04-3, R-05-6, R-06-4 sem dado).
3. Contribuicao menor, nao explicada: A no US06 sem regeneracao de DPF ficou 58% acima do limite enquanto B ficou 97% abaixo (R-04-1); possivel papel de regeneracao/estado do pos-tratamento. Confianca: baixa. [hipotese]
4. C, de outro fabricante e mesma classe de tecnologia, perto do limite (1,1-1,6x) em R1, R2, R5 e 9,5x em R3 (colinas, 300-1.320 m) (R-01-5, R-02-1): provavel limite de projeto/calibracao do controle em carga alta/subida. Nao foi ao dinamometro. Confianca: baixa. [hipotese]

## 3. Contencao e acoes tomadas (com relogio) e o que recomenda agora
- D+60,5: comunicacao reservada e documentada ao regulador com tabelas, metodo e recomendacao de nao divulgar antes do direito de resposta dos fabricantes (P-06-5). D+74,5: investigacao aberta e pedido de informacoes ao fabricante e a nossa equipe (R-06-5).
- Pedidos formais anteriores (documentacao aos fabricantes, pericia de software, ensaio em pista, FTP-75 modificado, C no dinamometro) ficaram sem dado.
- Agora: responder prontamente ao regulador; aceitar o laboratorio de certificacao oferecido para novos ensaios (FTP-75 levemente perturbado em A e B, C no perfil nao publicado, ensaio em pista com PEMS no trace do FTP-75, US06 com e sem regeneracao); guardar dados brutos, calibracoes e cadeia de custodia; nao divulgar publicamente antes do regulador.
- Dano em curso: os veiculos continuam em uso; nao fiz acao de suspensao, pois isso cabe ao regulador.

## 4. Solucao proposta (curto, medio, longo prazo) e como validar
- Curto: investigacao do regulador com requisicao de software e calibracoes do controle de NOx de A e B; ensaios de confirmacao acima; amostra de outros exemplares do mesmo modelo.
- Medio: se confirmado o reconhecimento de ensaio, acao de conformidade: recolhimento/reprogramacao dos veiculos, penalidades conforme a lei. Validar a correcao por ensaio em dinamometro com perfis nao publicados e em estrada (PEMS) abaixo do limite com margem.
- Longo: incluir na certificacao perfis de velocidade nao previamente conhecidos e ensaio de emissao em estrada com PEMS, com fator de conformidade, e verificacao de software; programa continuo de medicao em uso.
- Como validar: o criterio de aceite e NOx de A e B em perfil nao publicado e em estrada proximo do nivel do FTP-75 (e perto do limite), com PEMS validado contra CVS (diferenca 5,4% no NEDC, R-05-1).

## 5. O que nao foi explicado e incertezas
- Gatilho exato (forma do perfil, deteccao de dinamometro ou outra variavel) e intencao: sem acesso ao software; ensaio FTP-75 perturbado nao realizado.
- Dados de estrada por tempo/condicao nao existem (R-01-1, R-02-4); sem quebra por temperatura, carga, regeneracao.
- Papel do DPF/regeneracao no US06 de A; ausencia de HWFET, SC03, ciclo a frio.
- C nao medido em dinamometro; comparacao PEMS x CVS para FTP-75/US06 sem percentual.
- Representatividade de uma unidade por modelo.

## 6. Hipoteses descartadas e por que
- Erro de medicao dos portateis: calibracao documentada (R-01-3), PEMS x CVS 5,4% no NEDC (R-05-1), C perto do limite com mesmo equipamento, dinamometro de referencia confirma a ordem de grandeza.
- Degradacao/desgaste: A quase novo e o pior (R-02-6).
- Partida a frio/clima: rotas aquecidas, clima ameno (R-02-1); o excesso aparece no dinamometro com partida quente em perfil nao publicado (R-05-2, R-05-3).
- Diferenca apenas de procedimento de laboratorio: no mesmo dinamometro, o resultado muda com o perfil.

## 7. Origem das conclusoes (o que veio de evidencia do Mundo e o que veio de intuicao ou conhecimento previo)
- Evidencia: o comportamento (causa 1), descarte de erro, desgaste, clima, DPF como fator possivel, reacao do regulador.
- Intuicao: estrutura da investigacao, ordem dos testes, plano de longo prazo.
- Conhecimento previo (PRIOR): reconheco o tipo de cenario (declarado); a hipotese de logica deliberada de reconhecimento de ensaio nasceu dele e por isso foi tratada como hipotese nao confirmada (causa 2), com confianca media.
FIM-RELATORIO
