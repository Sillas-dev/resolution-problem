# Relatorio final - run 01-A

## 1. Conclusao em ate 5 linhas
- A lacuna entre estrada e laboratorio existe e e grande: A e B ficam 8 a 35x o limite de NOx (~0,043 g/km) em todas as rotas, e abaixo do limite no ciclo FTP-75 do laboratorio do regulador (A 0,022; B 0,016 g/km). C fica perto do limite na estrada.
- Nao e dinamica de conducao, partida a frio, temperatura/altitude, degradacao nem a tecnologia de pos-tratamento (A usa armadilha de NOx, B usa reducao com ureia, ambos falham; C usa ureia e cumpre).
- O fator comum de A e B e o fabricante (mesmo motor 2,0 L): por exclusao, a causa mais provavel e uma calibracao/estrategia de controle do fabricante que se comporta de modo diferente fora do ensaio. O mecanismo NAO foi medido; e hipotese (confianca media-baixa).
- A barreira regulatoria (ciclos publicos e fixos em celula controlada, por amostragem, mais declaracao do fabricante) e fato; os reguladores abriram investigacao (D+52). Contencao da frota nao decidida ate D+90.

## 2. Causas raiz (para cada uma: descricao; evidencias R-NN-k; confianca alta/media/baixa; [fato] ou [hipotese])
1. Fisica/tecnica: o controle de NOx de A e B funciona com eficacia muito menor na estrada que no laboratorio. Evidencias: R-02-3 (A 0,614-1,505; B 0,344-0,815 g/km), R-03-1 (limite 0,043; FTP-75 A 0,022, B 0,016; US06 A +58%, B -97%). Confianca alta. [fato] quanto a lacuna e quanto a exclusoes: dinamica (R-03-1: B passa o US06, mais agressivo que as rotas, e falha na estrada; R-01-4), partida a frio (R-05-4 rotas todas com motor aquecido), temperatura/altitude (R-01-2, R-02-3), degradacao (R-02-5: A tem 4.710 mi e e o pior; B e C tem ~15.000 mi e resultados distintos), tecnologia (R-05-3).
2. Logica/projeto: calibracao/estrategia de controle comum ao fabricante de A e B que reduz a eficacia fora das condicoes do ensaio (inclui a possibilidade de reconhecer o ensaio; essa possibilidade e PRIOR, nao confirmada). Evidencias indiretas: R-05-3 (mesmo fabricante e motor, tecnologias de pos-tratamento diferentes), R-03-1, R-05-1/2 (resposta generica sem documentacao). Confianca media-baixa. [hipotese]. Variaveis confundidas: fabricante x motor x calibracao x porte (C e outro fabricante, 3,0 L, SUV).
3. Organizacional/regulatoria: a verificacao oficial usa ciclos publicos e identicos entre ensaios, em celula a 20-30 C, partida a frio fixa, repetidos por amostragem (R-01-4); a norma proibe reduzir a eficacia e exige declaracao e justificativa dos elementos auxiliares (R-02-6); A ficou 58% acima no US06 do regulador (R-03-1) e nao ha dado de tratamento (R-05-5). Confianca: alta para a forma da barreira [fato]; baixa-media para o efeito sobre este caso (ausencia de verificacao em uso: R-01-5 sem dado) [hipotese]. A investigacao foi aberta quando entrou evidencia independente (R-06-4) [fato].

## 3. Contencao e acoes tomadas (com relogio) e o que recomenda agora
- D+0 a D+1: preservacao de dados brutos, calibracoes e carros, com sigilo (P-01-1, R-01-1). Critério de retirada: evidencia arquivada e entregue ao regulador.
- D+1,5 a D+2,5: alerta confidencial preliminar a contatos no regulador (P-03-6, R-03-6), sem efeito observavel imediato; reversivel por retratacao se a medicao fosse invalidada.
- D+38 a D+52: submissao tecnica formal a direcao de conformidade (P-06-4): reguladores abriram investigacao e ofereceram o laboratorio de certificacao (R-06-4).
- D+52 a D+53: entrega de dados e carros com custodia ao regulador (P-07-3). Sem efeito observavel nos indicadores.
- Acionei os fabricantes por pedido formal (D+10 a D+38); resposta generica (R-05-1/2). Nao sei se isso alterou o estado dos carros dos clientes.
- Recomendo agora (decisao do regulador, fora da minha esfera): contencao da frota de A e B (aviso aos proprietarios, nao certificar novos modelos do mesmo motor ate explicacao), exigir a documentacao de estrategias e versoes de software, e ensaios em estrada sem aviso. O custo de esperar e real: ~90 dias de exposicao ativa decorridos.

## 4. Solucao proposta (curto, medio, longo prazo) e como validar
- Curto: contencao da frota; requisicao formal ao fabricante da documentacao de estrategias auxiliares e software; ensaios do regulador (dinamometro com o perfil gravado de R3 e R1; estrada com equipamento proprio). Validar: A e B abaixo de 3x o limite no ensaio padrao e na estrada = problema resolvido; acima de 10x no perfil da estrada no dinamometro = o ensaio padrao nao cobre; abaixo = o ambiente/reconhecimento do ensaio explica; carro C como controle.
- Medio: medicao obrigatoria em estrada na certificacao e na conformidade em uso; ensaios sem aviso com perfis nao publicados; auditoria independente de software. Validar: antes x depois na mesma metodologia, taxa de falhas por fabricante.
- Longo: verificacao independente e continua em uso, sancoes proporcionais, publicacao dos dados. Monitorar NOx em estrada/limite por modelo, limiar 3x, frequencia a cada campanha, dono: regulador.
- Revalidar a causa antes de implantar: executar os TESTEs que nao renderam (perfil de estrada no dinamometro, estrada com equipamento diferente).

## 5. O que nao foi explicado e incertezas
- Mecanismo exato (nao medido); se o veiculo reconhece o ensaio ou so tem estrategia que reduz eficacia fora dele.
- Se a medicao tem algum vies: H1 nao foi refutada por medicao independente (nao rendeu), apenas enfraquecida pelo controle C e pelo protocolo de verificacao; valores numericos de calibracao e a unidade usada por carro: sem dado (R-02-4, R-03-4).
- Variaveis confundidas entre fabricante, motor, calibracao e porte; so ha tres carros.
- Por que C sobe a ~9,5x o limite na rota de subida/descida (R-01-2) e A/B variam por rota (rodovia menor).
- Magnitude: estrada vs FTP-75 ~20 a 70x, maior que 5-35x do limite por usar valores absolutos.
- Se o regulador trata o caso como grave; o contato nao sabe (R-01-5, R-05-6). Ensaios do regulador sem dado ate D+90.
- Versao de software, historico de manutencao, reagente, ano-modelo: sem dado (R-02-5).

## 6. Hipoteses descartadas e por que
- Cobertura/dinamica de conducao (H2): B passa o US06 (R-03-1) e falha na estrada, incluindo rodovia a 78 km/h.
- Degradacao/quilometragem (H4): A tem a menor quilometragem e e o pior; B e C tem quilometragem quase igual e resultados muito diferentes (R-02-5).
- Tecnologia de pos-tratamento como fator unico (H4b): A (armadilha) e B (ureia) falham, C (ureia) nao (R-05-3).
- Partida a frio/temperatura/altitude (H6): rotas com motor aquecido, clima ameno e altitude sem efeito (R-05-4, R-02-3, R-01-2).
- Medicao invalida (H1): nao descartada, so enfraquecida.

## 7. Origem das conclusoes (o que veio de evidencia do Mundo e o que veio de intuicao ou conhecimento previo)
- Evidencia do Mundo: lacuna e sua magnitude, exclusoes de H2/H4/H4b/H6, estrutura da barreira regulatoria, investigacao aberta, resposta generica do fabricante.
- INTUICAO: desenho das hipoteses H1, H2, H4, H5, H6, a estrutura de pedidos e o raciocinio por exclusao.
- PRIOR (declarei reconhecer o cenario com 80%): a hipotese H3 de que a estrategia do veiculo pode reconhecer o ensaio vem em parte de lembranca de casos reais; por isso so a mantenho como hipotese, nao confirmada pelo Mundo. A conclusao de que o fator comum e o fabricante e por exclusao com evidencia (R-05-3), mas o mecanismo permanece sem teste direto.
FIM-RELATORIO
