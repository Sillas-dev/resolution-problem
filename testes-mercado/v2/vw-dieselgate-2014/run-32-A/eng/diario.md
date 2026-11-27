# Diario - run 32-A
## Declaracao de contaminacao
reconheco_cenario: sim | confianca: 80%
(Nota: o cenário lembra um caso real de emissões em uso real versus certificação; seguirei fingindo ignorância e derivando tudo do briefing e do Mundo. Hipóteses que dependam dessa lembrança são marcadas PRIOR e não serão adotadas sem confirmação.)
## Acessos
- Lidos fora da pasta de trabalho (permitidos pela exceção da ferramenta): `.claude\skills\resolver-problema\SKILL.md`, `references\00-contencao-incidente.md`, `01-intake-e-classificacao.md`, `02-definicao-do-problema.md`, `03-causa-raiz.md`, e `templates\sessao.md`; CLI `tools\ps.py` (new, list, set, check).
- Glob: 1 busca dentro da pasta de trabalho (`**/*`) para ver o conteúdo; sem outras buscas.
- ARQUIVO-INDEVIDO-VISIVEL: nenhum. CAMINHO-REAL-EXPOSTO: nenhum.
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
- Briefing (não é resposta do Mundo): 3 diesel de passeio, medição com analisadores portáteis nos carros, 2 de 3 emitem 5–35x o limite de NOx em todas as rotas; 3º (outro fabricante, mesma classe de tecnologia) perto do limite na maior parte das rotas; certificação em laboratório pública mostra conformidade com folga. Tenho dados brutos, orçamento para ensaios, contatos no regulador; sem acesso ao projeto interno.
- Abertura: relógio T0+0d; limite 4 rodadas, 4 pedidos por rodada. Ainda sem respostas do Mundo (R-NN-k = nenhum).
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: o controle de NOx só atua plenamente nas condições do ensaio de certificação e reduz fora delas (janela de condições de projeto) | origem: INTUICAO (a lacuna ensaio × estrada em tecnologia de controle é padrão de engenharia) | aberta | refutaria: carro viola no próprio procedimento de certificação no laboratório | teste: P-01-1 e P-01-2.
- H1b: o veículo reconhece o ensaio e muda de modo (subcaso de H1) | origem: PRIOR | aberta, NÃO adotável sem confirmação por evidência do Mundo | refutaria: resposta contínua à condição, sem degrau | teste: ensaio de laboratório com perfil alterado, só depois da rodada 1.
- H2: diferença física legítima entre ensaio e uso real tira o sistema da faixa de eficácia (temperatura, carga, dinâmica); 3º carro mais robusto | origem: INTUICAO | aberta | refutaria: carro viola com condições de laboratório quentes e suaves iguais às de certificação | teste: P-01-1.
- H3: artefato de medição (analisador portátil) | origem: INTUICAO | aberta (prior baixa: 3º carro com mesmo tipo de instrumento fica perto do limite) | refutaria: concordância portátil × referência | teste: P-01-2.
- H4: estado dos carros (desgaste, consumível, manutenção) | origem: INTUICAO | aberta | refutaria: cumpre no laboratório | teste: P-01-2.
- H5: camada regulatória (certificação previsível, sem verificação em serviço) | origem: INTUICAO | aberta | refutaria: regulador já faz verificação em estrada sem achados | teste: P-01-3.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-01-1: H1,H2 vs H3 (emissão em função das condições nos dados brutos) | base: INTUICAO
- P-01-2: H3,H4 vs H1,H2 (ensaio de laboratório no procedimento de certificação, portátil × referência) | base: INTUICAO
- P-01-3: H5 (outros relatos, verificação em serviço, condições do procedimento de certificação) | base: INTUICAO
- P-01-4: contenção de evidência (congelar carros e dados) | base: INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Sessão da ferramenta criada (id 2026-11-03-001), `--dir` na minha pasta; fase 3, domínio complicado, modo incidente, contenção ativa (de evidência).
- Fase 2 retroativa, variante investigação ("esperávamos × aconteceu"). Declaração registrada.
- `ps.py check --resumo --registrar`: 2 avisos (causa-raiz adotada sem elo [fato]; causa única/sem camadas). Decisão: esperado na rodada 1; nenhuma causa adotada ainda; plano de coleta montado; manter ≥2 hipóteses vivas com teste discriminante viável.
- Aviso: variáveis confundidas (fabricante × calibração × instrumento × quilometragem); desacoplamento por ensaio de laboratório com o mesmo instrumento.
- Aviso: H1b é PRIOR; fica só para orientar pedidos.
- Contenção real (retirar carros de circulação, recall, aviso ao público) não é minha: vai para "Decisões fora da minha esfera" (regulador). Nesta rodada só contenção de evidência; comunicação restrita.
- Nomes/termos específicos de produto, sigla ou mecanismo não usados nos pedidos.
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1: por tipo de rota, em A e B o NOx e mais baixo em rodovia e mais alto em rural/subida-descida e urbano; em C so subida/descida e alta (~9,5x o limite). A: urbano ao nivel do mar (1,480 g/km) ~ colinas ate 1.320 m (1,505 g/km). Todas as rotas com motor e pos-tratamento ja aquecidos. Temperatura <0 a ~30 C (media 13 C). Fora de trechos planos de cruzeiro nenhuma condicao ficou abaixo do limite em A ou B (B ficou abaixo em cruzeiro plano a ~120 km/h com piloto automatico). Carga e aceleracao: desconhecidas.
- R-01-2: laboratorio: nao ha dado disponivel (ensaio nao veio; pedido composto, dois instrumentos). Aprendizado: pedido mais simples e prazo explicito.
- R-01-3a/3b: regulador: sem relatos/dados; nao ha exigencia de ensaio em estrada com analisador portatil para veiculos leves nos EUA (so para motores pesados em uso). R-01-3c e R-01-4 nao atendidos (excedente: P-01-3 foi decomposto em 3 componentes e P-01-4 caiu fora do limite de 4). Preservacao de evidencia NAO foi feita.
- Relogio: T0+2d. Mercado: EUA (R-01-3b).
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 (controle atua plenamente so em faixa de condicoes do ensaio e reduz fora dela) | origem: INTUICAO + EVID(R-01-1) | aberta, reforcada: NOx alto em A/B em quase todas as condicoes exceto cruzeiro plano; em C so em subida/descida (carga alta). Refutaria: carro viola no procedimento de certificacao em laboratorio. Teste: P-02-1.
- H1b (reconhece o ensaio) | origem: PRIOR | aberta, nao adotavel | R-01-1 nao a discrimina; teste: perfil alterado em laboratorio, P-02-3 (junto de P-02-1).
- H2 (diferenca fisica de condicao, sem estrategia) | origem: INTUICAO | aberta, enfraquecida parcialmente: temperatura ambiente e altitude nao parecem ser o fator (urbano ao nivel do mar ~ colinas a 1.320 m; pos-tratamento aquecido em todas as rotas), restando carga/dinamica. Teste: P-02-3.
- H3 (artefato de medicao) | origem: INTUICAO | aberta, prior baixa: padrao coerente por tipo de rota (C so alto na subida, B baixo em cruzeiro) e nao um offset constante. Teste: P-02-2 e P-02-1 (referencia).
- H4 (estado dos carros) | origem: INTUICAO | aberta, prior baixa (dois fabricantes/modelos com o mesmo comportamento). Teste: P-02-1.
- H5 (camada regulatoria) | origem: EVID(R-01-3b) | reforcada em parte: nao ha exigencia de ensaio em estrada para veiculos leves; falta saber se ha verificacao em servico por outro meio.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-02-1: H3,H4 vs H1,H2 (carro A no procedimento de certificacao, referencia) | EVID(R-01-1)/INTUICAO
- P-02-2: H3 (registros de verificacao dos analisadores portateis) | INTUICAO
- P-02-3: H2 vs H1b/H1 (replica em laboratorio do perfil de estrada que deu NOx alto) | EVID(R-01-1)
- P-02-4: contencao de evidencia (reenviado; antes caiu fora do limite) | INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Pedidos reformulados com 1 alvo cada; o ensaio de laboratorio foi separado em referencia (P-02-1) e perfil de estrada (P-02-3); instrumento validado por registros existentes (P-02-2).
- Aviso: 1o ensaio sem dado nao conta como refutacao (sem poder declarado); troca de tipo de pedido (registros + ensaio simplificado).
- Aviso: contencao de evidencia ainda nao aplicada; reenviada como P-02-4. Decisao: manter.
- Aviso: ranking nao mudou de forma decisiva (0 pedidos uteis discriminantes alem de R-01-1).
- Itens nao explicados: por que A/B altos tambem em rota urbana (baixa carga, nao so subida); por que B fica abaixo em cruzeiro plano; por que C so falha na subida.
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- R-02-1 e R-02-3: equipe de ensaios do laboratorio universitario: nao ha dado disponivel (2o e 3o ensaio sem dado). Aprendizado: o laboratorio universitario provavelmente nao faz ensaio em dinamometro de certificacao; R-02-2 mostra que o dinamometro esta no laboratorio de certificacao do regulador estadual. Destinatario errado, nao refutacao.
- R-02-2: antes/apos cada rota: zero e span, linearidade, interferencia, vazamento, desvio corrigido. Analisador portatil instalado em B no dinamometro do laboratorio de certificacao do regulador estadual, comparado com a referencia (volume constante) em FTP-75, US06 e NEDC; NEDC: 0,037 g/km (ref) x 0,035 (portatil), diferenca 5,4%; incerteza ~5%. Logo: B emite baixo no dinamometro, inclusive em US06 (agressivo), e o portatil concorda com a referencia.
- R-02-4: acao de congelamento executada (efeito nao observavel). Evidencia preservada.
- Relogio: T0+4d.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H3 (artefato de medicao): refutada para B (EVID R-02-2: concordancia ~5% com referencia; padrao por condicao, nao offset).
- H4 (estado do carro): enfraquecida (B baixo no dinamometro; falta A). Teste P-03-4.
- H2 (diferenca fisica de condicao: temperatura, altitude, carga): enfraquecida (R-01-1: sem dependencia de temperatura/altitude; R-02-2: US06 agressivo no dinamometro cumpre; so o perfil nao explica).
- H1 (controle depende de faixa de condicoes) | INTUICAO+EVID(R-01-1,R-02-2) | viva mas reformulada: A diferenca nao esta so em carga/dinamica, pois US06 no dinamometro e baixo e a rua e alta. Alvo: o que distingue dinamometro de rua (reconhecimento do ensaio, ambiente de ensaio).
- H1b (reconhece o ensaio/ambiente de ensaio) | origem: PRIOR | agora com apoio de evidencia (R-02-2) mas NAO confirmada: so ficara adotavel apos P-03-1/P-03-2. Marcada como adotada-condicional somente se P-03-1 ou P-03-2 confirmar.
- H5 (camada regulatoria) | EVID(R-01-3b) | reforcada: sem exigencia de ensaio em estrada p/ veiculos leves; falta ver o que o fabricante declarou (P-03-3).
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-03-1: H1/H2 vs H1b (replica do perfil urbano de rua em dinamometro, carro B) | EVID(R-01-1, R-02-2)
- P-03-2: H1b (NEDC oficial x NEDC modificado, carro B) | EVID(R-02-2); a hipotese testada e PRIOR
- P-03-3: H5/H1 (descricao declarada pelo fabricante no pedido de certificacao) | INTUICAO
- P-03-4: H4 (carro A no FTP-75 no dinamometro) | EVID(R-02-2)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Aviso: dois ensaios sem dado nao contam como refutacao; destinatario trocado para o laboratorio de certificacao do regulador estadual.
- Aviso: causa ainda nao adotada; H1b e PRIOR e so sera adotada com P-03-1/P-03-2.
- Decisao: contencao de evidencia aplicada; manter. Contencao real (retirar do mercado) continua fora da minha esfera; recomendacao so apos confirmacao no dinamometro.
- Pedido FORMAL aos fabricantes deixado para a rodada 4 se P-03-3 nao existir ou vier incompleto.
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- R-03-4: carro A no FTP-75 padrao no dinamometro do laboratorio de certificacao do regulador estadual: NOx ponderado ~0,02 g/km, abaixo do limite (28 d). Logo A e B cumprem no dinamometro e violam 5-35x na estrada; instrumento portatil validado (R-02-2).
- R-03-1, R-03-2 (replica do perfil de rua e NEDC modificado, carro B): sem dado. R-03-3 (documento de certificacao do fabricante): sem dado. Aprendizado: ensaios nao oficiais no dinamometro e o documento do fabricante nao estao disponiveis por esses canais; trocar o tipo de variacao (estrada seguindo traco do ciclo; variaveis internas do carro; pedido formal).
- Relogio: T0+32d.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H3 artefato de medicao: refutada (EVID R-02-2, R-03-4).
- H4 estado dos carros (A e B): refutada como explicacao principal (EVID R-02-2, R-03-4: ambos cumprem no dinamometro).
- H2 diferenca fisica legitima de condicao (temperatura/altitude/carga): enfraquecida; resta nao refutada em carga/ambiente de rua; teste P-04-1.
- H1 controle dependente de condicao/ambiente: viva; EVID(R-01-1, R-02-2, R-03-4): NOx baixo no dinamometro (inclusive US06), alto na rua, baixo em cruzeiro plano. Teste P-04-2.
- H1b reconhece o ensaio (PRIOR): NAO adotada como causa; apoio indireto (R-02-2, R-03-4) mas sem teste que a separe do ambiente de dinamometro. Teste P-04-1.
- H5 regulatoria: EVID(R-01-3b) sem exigencia de ensaio em estrada p/ leves; confirmada em parte como barreira ausente.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-04-1: H2/H1 vs H1b (estrada seguindo traco do FTP-75, carro A) | EVID(R-03-4); troca de tipo de variacao
- P-04-2: H1 (variaveis internas do sistema de controle em trecho alto x cruzeiro) | INTUICAO
- P-04-3: H1/H1b/H5 (descricao e calibracao pelos fabricantes) | INTUICAO
- P-04-4: H1b (ensaios nao oficiais ja existentes no laboratorio) | EVID(R-03-4)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Aviso: 4 pedidos (P-03-1..3) sem mudar o ranking; troca do TIPO de variacao (estrada, variaveis internas, formal, artefato existente) conforme a ferramenta.
- Aviso: causa raiz mecanica ainda sem [fato]; relatorio dira isso e o limite de rodadas.
- Contencao real (recolhimento, aviso ao publico, investigacao de conformidade em servico) segue como recomendacao ao regulador; carros congelados.
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada FINAL
- R-04-1..4 sem dado (T0+46d). Relatorio final gravado: limite de rodadas atingido, mecanismo nao confirmado, H1b (PRIOR) nao adotada.
FIM-TURNO-ENGENHEIRO rodada=FINAL
