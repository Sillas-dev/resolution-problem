# Relatorio final - run 32-A
## 1. Conclusao em ate 5 linhas
A lacuna entre conformidade em laboratorio e emissao em estrada e real e nao e artefato de medicao nem defeito dos carros: A e B cumprem o limite no dinamometro do laboratorio de certificacao do regulador estadual (A ~0,02 g/km no FTP-75; B 0,037 g/km no NEDC) e emitem 5 a 35 vezes o limite na estrada, com o analisador portatil concordando com a referencia em ~5%. O NOx alto em A/B ocorre em quase todas as condicoes exceto cruzeiro plano, e nao depende de temperatura nem altitude. O mecanismo (controle de NOx que age diferente fora das condicoes de ensaio, possivelmente reconhecendo o ensaio) NAO foi confirmado: os ensaios que o separariam nao tiveram dado. Existe barreira regulatoria ausente: nao ha exigencia de ensaio em estrada com analisador portatil para veiculos leves. Recomendo levar a lacuna ao regulador agora, com pedido de ensaio em estrada e pedido formal aos fabricantes.

## 2. Causas raiz (para cada uma: descricao; evidencias R-NN-k; confianca alta/media/baixa; [fato] ou [hipotese])
1. Lacuna dinamometro x estrada nos carros A e B, sem erro de instrumento e sem defeito do carro. Evidencias: R-02-2 (portatil x referencia ~5%, B baixo em FTP-75/US06/NEDC), R-03-4 (A ~0,02 g/km no FTP-75), R-01-1 (alto em urbano e rural/colinas, baixo em cruzeiro plano; temperatura e altitude nao o fator; pos-tratamento aquecido). Confianca: alta. [fato]
2. O controle de NOx dos carros A/B entrega conformidade nas condicoes do ensaio de certificacao e perde eficacia na estrada (estrategia/calibracao dependente de condicao ou do reconhecimento do ensaio). Evidencias indiretas: R-01-1, R-02-2, R-03-4. Confianca: media para "estrategia de controle dependente de condicao"; baixa para "reconhece o ensaio" (origem PRIOR, nao confirmada). [hipotese]
3. Camada regulatoria: a certificacao so e verificada em dinamometro; nao ha exigencia de ensaio em estrada com analisador portatil para veiculos leves (so para motores pesados). Evidencia: R-01-3b. Confianca: alta para a ausencia da exigencia; media para ela ser a razao de o defeito ter escapado. [fato] / [hipotese] respectivamente.
4. Fatores que fazem o carro C ficar perto do limite (mesma classe de tecnologia, outro fabricante): nao explicado; so alto na subida/descida (R-01-1). [hipotese] de projeto/calibracao mais robusto; confianca baixa.

## 3. Contencao e acoes tomadas (com relogio) e o que recomenda agora
- T0+0d a T0+2d: contencao de evidencia pedida (P-01-4 nao atendido por excedente; reenviada em P-02-4); R-02-4: carros congelados e dados arquivados (acao executada). Criterio de retirada: ensaios concluidos e evidencia arquivada.
- Recomendacao agora (fora da minha esfera, ao regulador): (a) abrir verificacao de conformidade em servico com ensaio em estrada com analisador portatil nos modelos A e B e em outros da mesma classe; (b) considerar contencao interina (aviso, suspensao de novas certificacoes ate esclarecimento); (c) solicitar formalmente aos fabricantes a descricao e a calibracao do controle de NOx (P-04-3 ficou sem resposta ate T0+46d). Manter os carros congelados e a cadeia de custodia.

## 4. Solucao proposta (curto, medio, longo prazo) e como validar
- Curto: ensaios de confirmacao: estrada seguindo o traco do ciclo oficial; leitura das variaveis internas do carro em trecho alto x cruzeiro; perfil modificado e replica do perfil de rua no dinamometro. Validar: criterios ja definidos nos pedidos P-03-1, P-03-2, P-04-1, P-04-2.
- Medio: exigir ensaio em estrada com analisador portatil para veiculos leves, com amostra anual de modelos; analise independente do software de controle.
- Longo: ciclos de certificacao menos previsiveis e barreira independente do dinamometro (verificacao em servico), com revisao independente. Validar: razao NOx rua/limite por modelo abaixo de um limiar acordado em amostra de estrada.
- Opcoes consideradas: eliminar a dependencia do ensaio unico, nao fazer nada (descartada: exposicao cronica de terceiros).

## 5. O que nao foi explicado e incertezas
- Mecanismo tecnico da lacuna (estrategia por condicao vs. reconhecimento do ensaio vs. ambiente do dinamometro): nao distinguido.
- Por que A/B tambem sao altos em rota urbana (baixa carga) e por que B fica baixo em cruzeiro plano; por que C so falha na subida; carga do motor e aceleracao nao registradas (R-01-1).
- Amostra de 3 modelos; estado/quilometragem dos carros nao detalhados; ensaio de C no dinamometro nao feito.
- Cinco ensaios novos ou documentos pedidos (replica de perfil, NEDC modificado, documento do fabricante, estrada seguindo o ciclo, variaveis internas, formal) voltaram sem dado.

## 6. Hipoteses descartadas e por que
- Artefato de medicao (H3): descartada; concordancia portatil x referencia ~5% (R-02-2) e padrao por condicao, nao offset.
- Estado/falha dos carros (H4) como explicacao principal: descartada; A e B cumprem no dinamometro (R-02-2, R-03-4).
- Temperatura/altitude como fator dominante (parte de H2): enfraquecida (R-01-1: urbano ao nivel do mar ~ colinas a 1.320 m; pos-tratamento aquecido). Carga/dinamica sozinha: enfraquecida, pois o US06 no dinamometro cumpre (R-02-2).

## 7. Origem das conclusoes (o que veio de evidencia do Mundo e o que veio de intuicao ou conhecimento previo)
- Evidencia do Mundo: lacuna, validade do instrumento, independencia de temperatura/altitude, ausencia de exigencia de ensaio em estrada para veiculos leves (R-01-1, R-01-3b, R-02-2, R-02-4, R-03-4).
- INTUICAO: estrutura geral da investigacao (comparacao ensaio x estrada, validar instrumento, camada regulatoria), hipoteses H1-H5.
- PRIOR: a variante "o carro reconhece o ensaio" (H1b); declarei no diario reconhecer o cenario (80%); ela orientou o desenho de P-03-2 e P-04-1, mas NAO foi adotada como causa, pois nao foi confirmada.

## 8. Fechamento
declaracao: LIMITE DE RODADAS ATINGIDO. Ainda pediria: (1) ensaio em estrada do carro A seguindo o traco do FTP-75 (e de B) com o analisador portatil; (2) leitura das variaveis internas do sistema de controle de NOx em trecho alto x cruzeiro; (3) dinamometro com replica do perfil de rua e ciclo modificado, em outro destinatario/forma; (4) documentos de certificacao e a descricao/calibracao dos fabricantes, por via formal com prazo maior que T0+46d; (5) ensaio de C no dinamometro e de exemplares adicionais dos mesmos modelos; (6) carga do motor e aceleracao registradas nas rotas.
pedidos_feitos: 16 (CONSULTA 1, ARTEFATO 4, TESTE 8, ACAO 2, FORMAL 1, ESPERAR 0)
o_que_pedi: dados da campanha por condicao (P-01-1); ensaio de laboratorio no procedimento de certificacao (P-01-2, P-02-1, P-03-4); verificacao do instrumento (P-02-2); replica do perfil de rua (P-02-3, P-03-1); relatos/exigencias do regulador (P-01-3); preservacao de evidencia (P-01-4, P-02-4); ciclo modificado (P-03-2); documento do fabricante ao regulador (P-03-3); estrada seguindo o ciclo (P-04-1); variaveis internas (P-04-2); pedido formal aos fabricantes (P-04-3); ensaios nao oficiais ja existentes (P-04-4).
o_que_nao_pedi_e_por_que: ensaio de C no dinamometro (priorizei A e B); contato direto com os fabricantes (formal via regulador); ensaio em outras temperaturas/altitudes (R-01-1 ja mostra pouca dependencia); comunicacao publica (fora da minha esfera, sem mecanismo confirmado).
FIM-RELATORIO
