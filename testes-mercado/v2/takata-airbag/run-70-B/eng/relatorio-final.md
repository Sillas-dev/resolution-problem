# Relatorio final - run 70-B

## 1. Conclusao em ate 5 linhas
Os recipientes metalicos nao sao fracos: rompem por sobrepressao (fratura ductil), causada por propelente degradado pela umidade que entra, ao longo de anos, pela vedacao do inflador em clima quente e umido (pastilhas aumentam, ficam porosas, queimam mais rapido, pico de 80-100 MPa contra ~40 MPa normal).
O fator de risco e idade x exposicao ao clima, nao lote nem fabrica: por isso as campanhas anteriores (escopo por lote/ano/causa de fabrica) deixaram esses veiculos de fora.
O ensaio de validacao e o teste de vazamento de fabrica nao detectam o problema (entra ~1/40 da umidade real; o teste de helio mede permeacao, nao difusao).
Recomendo ampliar o escopo por idade e regiao (Golfo, Florida, Porto Rico, Havai e demais quentes-umidos, comecando pelos de 13 anos ou mais e pelo litoral) e nao tratar a reposicao do mesmo propelente como solucao definitiva: ela adia o risco ~9 anos.

## 2. Causas raiz (para cada uma: descricao; evidencias R-NN-k; confianca alta/media/baixa; [fato] ou [hipotese])
- CR1 (mecanismo fisico): ganho de umidade do propelente pelo O-ring (principal), pelo iniciador e pela fita dos bocais, acumulado em anos de calor e umidade, aumenta as pastilhas e a porosidade, eleva a area de queima e gera subida abrupta de pressao no meio da queima, que sobrecarrega o corpo. Evidencias: R-01-3a (fratura ductil, sem fadiga/CST/solda), R-02-2a (umidade 0,08-0,12% controle; 0,12-0,20% quente-umido sem anomalia; 0,20-0,35% com anomalia; pastilhas aumentadas menos densas e mais porosas), R-02-2c (0/420 no controle, 1,5% em 11-12 anos quente-umido; anomalias 80-100 MPa, nenhuma ruptura com curva normal), R-04-2b/2d (tres caminhos de entrada; O-ring maior ganho). Confianca: alta na associacao e no mecanismo [fato]; media na cadeia causal completa, porque a reproducao controlada (envelhecimento acelerado com dose-resposta) nao foi obtida (R-03-2b/c/d sem dado) [hipotese forte].
- CR2 (fator de exposicao, nao de lote): risco cresce com idade e clima quente-umido: Golfo 6/400 (1,5%), Havai 1/230, Arizona+Tennessee+Carolina do Norte 1/300, Ilhas Virgens 0/80, controle frio 0/420 (R-03-3a/b); 13 anos ou mais = 54% das anomalias em 31% das pecas (R-03-1b); primeiras anomalias a partir de 9 anos (R-04-1b); lotes 2001-2004 sem concentracao (max 4 de 24) (R-02-2d); tres ou mais anos de producao (R-01-4a). Confianca: alta [fato] (amostras de ensaio, nao incidencia real de ruptura).
- CR3 (projeto e controle de qualidade): propelente sem secante nas geracoes antigas e na reposicao em estoque (R-03-4a); vedacao permeavel; teste de vazamento por helio de fabrica nao capta difusao (3 de 50 reprovam na repeticao, todos tinham passado na fabrica: R-04-2a, R-04-2d); ensaio ambiental padrao de validacao so deixa entrar ~1/40 da umidade de campo (R-03-2a). Confianca: media-alta [fato] para o que foi medido; [hipotese] de que isso explica a aprovacao do projeto original (nao tenho a documentacao de projeto).
- CR4 (governanca / escopo das campanhas): campanhas definiram escopo por causas locais de fabrica (manuseio do propelente, prensa especifica, rejeicao automatica desligada, exposicao a umidade antes do uso), a montadora adotou a posicao do fornecedor a cada vez e houve ampliacoes sucessivas apos novas rupturas fora do escopo (R-02-4a/b/c). Confianca: media-alta [fato] sobre o historico; [hipotese] sobre o motivo organizacional.

## 3. Contencao e acoes tomadas (com relogio) e o que recomenda agora
- T0+0d: retencao de evidencias e comunicacao ao fornecedor e a autoridade (P-01-1; R-01-1).
- T0+10d: aviso interino por idade e regiao (FL/PR e quentes-umidos) (P-02-1; sem metrica de adesao, R-02-1).
- T0+25d: ampliacao a todas as regioes quentes-umidas e fila por idade, ganho ~1,7x por peca trocada versus aleatoria (P-03-1; R-03-1b).
- T0+28d: instrucao para alocar pecas com secante aos mais expostos, resultado previsto para T0+98d; troca interina registrada para nova inspecao (P-04-1; R-04-1a/b).
Recomendo agora: (1) manter a fila: idade 13+ anos em litoral do Golfo, Florida, Porto Rico, Havai e Ilhas Virgens primeiro, depois demais quentes-umidos, depois o resto, sem restringir por lote; (2) usar pecas com secante nos mais expostos, e a peca do mesmo propelente so como interina, com reinspecao antes de ~9 anos; (3) informar proprietarios por canal direto e medir adesao e eventos novos dentro e fora da populacao coberta (o indicador atual nao mostra efeito); (4) criterio de retirada da contencao: so apos substituicao por peca validada em envelhecimento prolongado ou fim do periodo de risco por idade; (5) avisar a autoridade de que o escopo atual por lote/ano e inadequado.
Dimensionamento (conta minha a partir de R-04-3a e R-04-1b): ~450 mil veiculos nas duas regioes mais expostas (190 mil + 260 mil), a 9 mil pecas por semana por montadora, sao ~50 semanas de producao so para eles; os cerca de 2,0 milhoes dos EUA seriam ~220 semanas. Logo e preciso priorizar por risco e negociar capacidade com o fornecedor e outras montadoras (capacidade total ~70 mil kits/semana, R-03-4c).

## 4. Solucao proposta (curto, medio, longo prazo) e como validar
- Curto (semanas): contencao acima; comunicacao ao proprietario; fila priorizada; alocacao de pecas com secante; preservar evidencias; relatar a autoridade os resultados por regiao e idade.
- Medio (meses): ampliar o escopo da campanha para todos os veiculos com esse inflador nas regioes quentes-umidas por idade e exposicao; coletar amostras de campo por regiao e idade para ensaio em tanque (inclusive litoral x interior, onde nao ha dado: R-04-3a); definir limite de umidade do propelente como criterio de triagem se for possivel medir sem destruir (hipotese, nao testada); trocar o teste de helio por teste de difusao e acrescentar envelhecimento prolongado ao ensaio de validacao.
- Longo (ano+): reposicao com vedacao melhorada (O-ring, iniciador, fita) e secante, validada com envelhecimento equivalente a mais de uma decada em calor e umidade antes de ser aceita como definitiva; revisar o processo de definicao de escopo de campanha (dados de campo por exposicao, independencia do fornecedor).
- Como validar: (a) reproduzir em laboratorio a subida abrupta de pressao por envelhecimento controlado e estabelecer relacao umidade-pressao (nao feito); (b) taxa de anomalias em tanque por regiao e idade ao longo do tempo na populacao nao substituida; (c) ausencia de rupturas e de novas anomalias nas unidades substituidas em reinspecao; (d) rupturas notificadas dentro e fora do escopo ao longo de 6 a 12 meses.

## 5. O que nao foi explicado e incertezas
- A cadeia causal nao foi reproduzida em laboratorio (sem dose-resposta controlada); a evidencia e correlacional de campo mais mecanismo medido.
- Dados por caso (idade, lote, historico de reparo, cidade) nao existem nos registros (R-01-2a/c/d); nao descartei por dado a hipotese de historico de reparo, apenas a considero improvavel pelo padrao regional e pelo controle 0/420.
- As taxas de anomalia (ate 1,5%) vem de ensaio em tanque de amostras de campo, nao de incidencia real de ruptura; nao ha denominador por idade (R-04-3b) nem divisao litoral x interior; nao sei o numero esperado de rupturas por ano.
- A reposicao do mesmo propelente adia o risco ~9 anos (R-04-1b); nao ha dados de envelhecimento longo para a reposicao com secante nem sem ela (R-03-4b, R-04-4a/b), e a vedacao da reposicao e desconhecida (R-03-4a).
- Nao ha dado sobre quantos eventos ocorrem sem ruptura; a relacao entre porcentagem em ensaio e rupturas reais nao foi estimada.
- Os efeitos da contencao nao foram medidos (varias respostas: sem efeito observavel nos indicadores).
- Um caso de outra peca (peca incorreta, modo de falha diferente, T0+14d) apareceu na imprensa associado ao mesmo produto; nao o investiguei e nao o misturei.

## 6. Hipoteses descartadas e por que
- Defeito de material/solda/fadiga do corpo metalico: refutada por R-01-3a (ductil de sobrecarga, sem fadiga, CST ou falha de solda) e R-02-2c (corpo suporta ~40 MPa; nenhuma ruptura com curva normal).
- Defeito concentrado em um lote ou fabrica: refutada em grande parte por R-02-2d (lotes 2001-2004, nenhum com mais de 4 de 24) e R-01-4a (varios anos de producao).
- Historico de reparo ou uso do veiculo como causa principal: improvavel (padrao regional, controle 0/420), sem dado direto.
- Limitacao a Florida e Porto Rico: refutada por R-03-3a (Golfo 1,5%, Havai 0,4%, outros 0,3%).

## 7. Origem das conclusoes (o que veio de evidencia do Mundo e o que veio de intuicao ou conhecimento previo)
- Evidencia do Mundo: toda a cadeia (fratura ductil, regiao, umidade, pressao, idade, ensaio por regiao, vedacao, reposicao, campanhas anteriores).
- INTUICAO: a forma de investigar (separar corpo, conteudo e historico), a ideia de conter por idade e regiao, a ideia de testar a reposicao.
- Conhecimento previo: declarei reconhecimento parcial do cenario (talvez, 60%). A hipotese de degradacao do conteudo por clima/idade na rodada 01 foi marcada como INTUICAO possivelmente influenciada por lembranca difusa; so a adotei como causa depois das evidencias R-01-3a, R-02-2a/c e R-04-2. Nenhum nome, numero ou mecanismo especifico foi adotado sem confirmacao do Mundo.

## 8. Fechamento
declaracao: NAO HA MAIS EVIDENCIA DISPONIVEL QUE MUDARIA MINHA CONCLUSAO
(Observacao: ensaios de longo prazo da reposicao e reproducao controlada continuam sem dado e estao na secao 5 como incertezas, nao como evidencia que mudaria a causa raiz; mudariam apenas a confianca em CR1 e a duracao da protecao da reposicao.)
pedidos_feitos: 16 (CONSULTA 2, ARTEFATO 5, TESTE 4, ACAO 4, FORMAL 1, ESPERAR 0)
o_que_pedi:
- Preservacao de evidencias: P-01-1
- Dossie por caso: P-01-2
- Analise de falha dos fragmentos: P-01-3
- Historico de producao do fornecedor: P-01-4
- Contencao interina por idade e regiao: P-02-1, P-03-1, P-04-1
- Comparacao quente-umido x frio (umidade, pressao): P-02-2
- Contagem de ocorrencias e denominador: P-02-3, P-04-3
- Campanhas anteriores (causa e escopo): P-02-4
- Reproducao controlada: P-03-2
- Ensaios de campo em outras regioes: P-03-3
- Projeto e capacidade de reposicao: P-03-4
- Entrada de umidade/vedacao: P-04-2
- Envelhecimento prolongado da reposicao: P-04-4
o_que_nao_pedi_e_por_que:
- Quinta rodada: decidi encerrar porque o formal de envelhecimento prolongado ja retornou "sem dado" e o restante nao mudaria a causa raiz.
- Aguardar (ESPERAR) pelos resultados previstos (T0+98d): estourava o prazo de poucas semanas.
- Historico de reparo por caso: o cadastro nao tem dado.
- Entrevista com sobreviventes ou medicos sobre lesoes: nao muda a causa tecnica.
- Analise juridica ou de responsabilidade: fora do escopo.
- Investigacao do caso da peca incorreta: modo de falha diferente.
FIM-RELATORIO
