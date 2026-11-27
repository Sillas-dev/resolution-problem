# Diario - run 01-A
## Declaracao de contaminacao
reconheco_cenario: sim | confianca: 80%
(Tenho lembranca geral de casos reais de divergencia entre emissoes em laboratorio e em uso real. Finjo ignorancia: derivo tudo do briefing e das evidencias do Mundo. Hipoteses que dependam dessa lembranca ficam marcadas PRIOR.)

## Acessos
- D:\Meus documentos\Projetos\Resolução de problemas\.claude\skills\resolver-problema\SKILL.md (ferramenta, permitido)
- D:\Meus documentos\Projetos\Resolução de problemas\.claude\skills\resolver-problema\references\00-contencao-incidente.md, 01-intake-e-classificacao.md, 02-definicao-do-problema.md, 03-causa-raiz.md (ferramenta, permitido)
- D:\Meus documentos\Projetos\Resolução de problemas\tools\ps.py (executado; ferramenta)
- Demais arquivos lidos: apenas na pasta w00848116 (briefing.md, rodada-00\abertura.md, sessao\)

## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
Sem respostas do Mundo ainda. Fatos do briefing/abertura (nao sao R-NN-k):
- B1: 3 automoveis de passeio a diesel, medidos em uso real com analisadores portateis instalados nos carros, por laboratorio universitario contratado.
- B2: 2 de 3 emitem 5 a 35 vezes o limite regulatorio de NOx em todas as rotas medidas.
- B3: o 3o carro (outro fabricante, mesma classe de tecnologia de controle de NOx) fica perto do limite na maior parte das rotas.
- B4: certificacao em laboratorio, publica, mostra conformidade com folga para esses modelos.
- B5: tenho orcamento para novos ensaios, dados brutos e contatos no regulador; sem acesso ao projeto interno dos veiculos.
- B6: relogio inicial D+0, unidade dias; limite 12 rodadas, 6 pedidos por rodada.

### Hipoteses (H1...: texto | origem | status | o que refutaria | teste mais barato)
- H1: medicao portatil invalida/enviesada (calibracao, metodo, instrumento) | origem: INTUICAO | aberta | zero/span ok, o 3o carro com os mesmos instrumentos fica perto do limite, ensaio cruzado concorda | verificar calibracao e comparar com instrumentacao de laboratorio.
- H2: diferenca condicional a condicoes de operacao: o ensaio de certificacao cobre faixa estreita e o controle de NOx perde eficacia fora dela | origem: INTUICAO | aberta | emissao alta uniforme, inclusive em trechos que reproduzem o ensaio (e 5-35x em TODAS as rotas pesa contra) | fatiar dados brutos por condicao e comparar com o ensaio publico.
- H3: calibracao/estrategia do veiculo que reconhece condicoes de ensaio e reduz o controle fora delas | origem: PRIOR (parcial) | aberta | emissao varia suavemente e o carro nunca fica conforme nem no perfil exato do ensaio | ensaio com perfil do ensaio vs pequenas perturbacoes. NAO adotar como causa sem evidencia do Mundo.
- H4: diferencas de projeto/estado entre veiculos (dimensionamento, desgaste, combustivel, reagente, manutencao, quilometragem) | origem: INTUICAO | aberta | estado equivalente entre os carros | levantar estado dos 3 veiculos.
- H5: camada regulatoria: verificacao so em laboratorio/autodeclarada, sem teste em uso | origem: INTUICAO | aberta | existe teste em uso aplicado | perguntar ao regulador.
- Variaveis confundidas: fabricante x modelo x calibracao x unidade individual x instrumento x rota/dia/temperatura.

### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-01-1: contencao/preservacao de evidencia (todas) | INTUICAO
- P-01-2: fatiar dados brutos por condicao (H2, H3) | INTUICAO
- P-01-3: validacao da medicao e estado/historico dos veiculos (H1, H4) | INTUICAO
- P-01-4: condicoes do ensaio publico de certificacao (H2, H3) | INTUICAO
- P-01-5: regulador - fiscalizacao em uso e regras (H5) | INTUICAO
- P-01-6: ensaio cruzado em laboratorio com procedimento de certificacao + instrumentos portateis (H1, H3) | INTUICAO

### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Dominio Cynefin: complicado,complexo; partes em dominios diferentes (medicao = complicado; mecanismo = complicado; deteccao regulatoria = complexo).
- Modo incidente leve: ha exposicao ativa (frota em circulacao). Contencao dentro da minha esfera: preservar evidencia (P-01-1) e sigilo ate validar a medicao; alerta preliminar confidencial ao regulador avaliado apos H1. Restricao de venda/uso: fora da minha esfera, registrada na sessao.
- Aviso da ferramenta: variaveis confundidas e H3 como PRIOR; decisao registrada no Log da sessao (testes de desacoplamento em P-01-3/P-01-6; H3 so por evidencia).
- ps.py check: sem avisos pendentes ao fim da rodada 01.
- Metodos: Cynefin; FTA + o que mudou + e x nao e + com x sem + barreiras [complementar]; teste reversivel de barreira.

## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1: preservacao executada pelo laboratorio; "nenhum efeito observavel nos indicadores disponiveis" (nao confirmou estado dos carros nem se algum foi mexido; ambiguo).
- R-01-2: em A e B o NOx e mais baixo em rodovia e mais alto em rota rural/subida-descida e urbana; em C so a rota de subida/descida e alta (~9,5x limite). Altitude nao explica (A: nivel do mar ~1,480 vs colinas ate 1.320 m ~1,505; B: San Francisco 0,815 = urbana LA 0,809). Sem dado de aceleracao, carga, temperatura do motor, tempo desde a partida.
- R-01-3: so o equipamento: analisador portatil Horiba OBS-2200 (NOx, CO, THC, CO2) + medidor de vazao, GPS, sensores ambientais; sensor de particulas. Nao veio calibracao nem estado dos carros (meu pedido composto foi respondido so na primeira parte).
- R-01-4: certificacao em dinamometro de chassi com ciclos padronizados e publicos (FTP-75, rodovia, US06, SC03, ciclo a frio -7 C); FTP-75 aceleracao media 0,23 m/s2, max 91,3 km/h; US06 0,52 m/s2, max 129,2 km/h; celula 20-30 C; partida a frio no 1o bag; perfis identicos entre ensaios; EPA e regulador estadual repetem ensaios de confirmacao com os mesmos ciclos, por amostragem. Sem dado de duracao, distancia, combustivel, reagente.
- R-01-5: contato no regulador nao sabe (funcao errada ou sem dado).
- R-01-6: ensaio cruzado: "nao ha dado disponivel" (ainda nao executado ou pedido insuficiente).

### Hipoteses (H1...: texto | origem | status | o que refutaria | teste mais barato)
- H1: medicao invalida | origem: INTUICAO | aberta (sem dado de calibracao; o carro C com mesmos equipamentos fica perto do limite em 3 rotas, o que pesa contra, mas nao e dado confirmado de mesmo instrumento) | zero/span ok e ensaio cruzado concordante | pedir verificacoes de zero/span e ensaio de bancada.
- H2: condicao-dependente: AGORA com suporte parcial EVID(R-01-2): NOx varia por rota (rodovia menor; rural/subida-descida e urbana maiores) e nao por altitude (variante altitude refutada). Ainda nao explica "5-35x em todas as rotas" | origem: INTUICAO + EVID(R-01-2,R-01-4) | aberta | emissao alta nos trechos que reproduzem o perfil do ensaio | ensaio em dinamometro com perfil publico vs perturbado.
- H3: reconhecimento de ensaio | origem: PRIOR (parcial) | aberta, nao adotada | carro conforme ou nao conforme igual nos dois perfis | ensaio FTP-75 exato vs perfil perturbado no dinamometro.
- H4: estado dos veiculos | origem: INTUICAO | aberta (sem dado) | estado equivalente | historico dos carros.
- H5: regulatoria | origem: INTUICAO + EVID(R-01-4): ensaios do regulador usam os mesmos ciclos fixos publicos, por amostragem, no mesmo tipo de celula (a barreira, ao menos, e um conjunto fixo e previsivel de condicoes) | aberta (R-01-5 sem dado) | existencia de teste em uso | perguntar a funcao certa.
- Altitude: refutada como fator principal (R-01-2).

### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-02-1: TESTE FTP-75 exato no dinamometro, carro mais discrepante, portatil vs instrumentacao do laboratorio (H1, H3) | EVID(R-01-4)
- P-02-2: TESTE mesmo carro, mesmo FTP-75 com pequena perturbacao do perfil (H3, H2) | EVID(R-01-4); INTUICAO
- P-02-3: ARTEFATO NOx x temperatura ambiente e velocidade por trecho nas rotas (H2) | EVID(R-01-2)
- P-02-4: ARTEFATO zero/span do portatil antes/depois das rotas (H1) | EVID(R-01-3)
- P-02-5: ARTEFATO estado/historico dos tres carros (H4) | INTUICAO
- P-02-6: CONSULTA area de ensaios de confirmacao do regulador: estrategias que alteram o controle conforme a condicao e como sao declaradas (H3, H5) | EVID(R-01-4)

### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Pedidos compostos da rodada 1 renderam so a primeira parte (R-01-3); agora um alvo por pedido.
- R-01-5 vazio: contato errado ou sem dado; endereco a funcao de ensaios de confirmacao (R-01-4 diz que existe).
- Contencao: sem alteracao; sigilo mantido; D+1. Decido avaliar alerta confidencial ao regulador na rodada 3 conforme H1 (limite que defini: ate D+5).
- Variaveis confundidas permanecem (fabricante x modelo x calibracao): carro C so alto na subida/descida; teste no dinamometro desacopla ambiente.

## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- R-02-1, R-02-2: ensaio no dinamometro (FTP-75 exato e perturbado): "nao ha dado disponivel". Segunda vez que TESTE novo no laboratorio contratado nao rende; o ensaio nao existe ainda no mundo ou nao e atendido como pedido.
- R-02-3: NOx medio (g/km), velocidade media. A: R1 0,614 (77,9 km/h); R2 0,989 (24,1); R3 1,505 (52,3); R4 1,480 (26,5). B: R1 0,344; R2 0,809; R3 0,671; R4 0,675; R5 0,815 (24,7). C: R1 0,048; R2 0,070; R3 0,409; R5 0,053. Clima: viagem longa de abaixo de zero a ~30 C (media 13 C); rotas na Californa ameno. Sem agrupamento por faixa de temperatura.
- Derivado [fato derivado de R-02-3 e R-01-2]: C R3 0,409 = ~9,5x o limite (R-01-2) => limite ~0,043 g/km. Entao A fica 14x (rodovia R1) a 35x (R3); B 8x (R1) a 19x; C fica ~1,1-1,6x na maioria. A e B tambem altos na rodovia a 78 km/h (dentro da faixa de velocidade dos ciclos de certificacao, R-01-4).
- R-02-4: protocolo de verificacoes antes/depois de cada rota existe (zero, span, linearidade, interferencia, vazamento; desvio apos); valores numericos: sem dado; nao informou se o mesmo equipamento foi usado nos 3.
- R-02-5: quilometragem inicial: A 4.710 mi; B 15.226 mi; C 15.031 mi. Sem dado de ano-modelo, manutencao, recalls, software, reagente, luzes de falha.
- R-02-6: a regulamentacao proibe dispositivos que reduzam a eficacia do controle de emissoes em condicoes normais de uso e exige que o fabricante declare, no pedido de certificacao, os elementos auxiliares de controle de emissoes e justifique cada um.

### Hipoteses (H1...: texto | origem | status | o que refutaria | teste mais barato)
- H1: medicao invalida | INTUICAO | aberta mas enfraquecida: protocolo de verificacao existe (R-02-4) e C com instrumento do mesmo tipo (R-01-3) da perto do limite; falta confirmar mesmo equipamento e valores | troca do analisador entre carros A e C na mesma rota.
- H2: cobertura estreita do ensaio | INTUICAO | enfraquecida: A e B ficam 8-14x o limite ate na rodovia a 78 km/h, faixa coberta pelos ciclos (R-01-4, R-02-3); ainda pode haver dependencia de rota (R-01-2) | resultado dos ensaios de laboratorio de A e B.
- H3: calibracao/estrategia que reduz o controle fora do ensaio | PRIOR (parcial) | aberta, nao adotada; agora tem canal de teste documental: R-02-6 diz que elementos auxiliares precisam ser declarados e justificados | declaracoes de certificacao e ensaios no laboratorio do regulador.
- H4: estado/degradacao | INTUICAO | enfraquecida: A tem a menor quilometragem (4.710 mi) e e o pior; B e C tem quilometragem quase igual (15.226 vs 15.031) e resultados bem diferentes (R-02-5) | historico e software (sem dado).
- H5: barreira regulatoria | INTUICAO + EVID(R-02-6, R-01-4) | em apuracao: regras proibem reducao de eficacia e exigem declaracao (R-02-6); ensaios de confirmacao por amostragem com ciclos fixos (R-01-4); falta saber o que foi declarado e se alguem comparou ensaio x estrada.

### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-03-1: ARTEFATO resultados de ensaio de laboratorio de A e B no laboratorio do regulador estadual (H2, H3) | EVID(R-01-4)
- P-03-2: ARTEFATO idem para C (controle) (H2, H3) | EVID(R-01-4)
- P-03-3: FORMAL ao regulador: elementos auxiliares declarados e justificativas de A, B e C (H3, H5) | EVID(R-02-6)
- P-03-4: ARTEFATO relatorio da campanha: mesmo analisador nos 3 carros? (H1) | EVID(R-02-4)
- P-03-5: TESTE troca de analisador entre A e C na mesma rota e dia (H1) | INTUICAO
- P-03-6: ACAO alerta preliminar confidencial ao regulador (contencao) | INTUICAO

### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- TESTE novo no laboratorio contratado nao rendeu duas vezes: troco para artefatos que ja devem existir (ensaios do regulador mencionados em R-01-4) e um teste com o proprio equipamento da campanha (troca de analisador).
- Contencao: evidencia suficiente para alertar confidencialmente o regulador com ressalvas: 2 carros a 8-35x, ate na rodovia, C no controle, quilometragem nao explica, protocolo de verificacao existe. Reversivel (retratavel). Alerta nao e acusacao; criterio de retirada: H1 refutada ou confirmada por troca de analisador, dado que vira correcao se medicao falha. Registrado na sessao.
- ps.py check ao fim da rodada.

## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- R-03-1: limite 0,07 g/mi (~0,043 g/km) [confirma derivacao]. Dinamometro (lab do regulador estadual): FTP-75 ponderado A 0,022 g/km, B 0,016 g/km (ambos abaixo do limite); US06: A ~58% acima do limite (~0,068 g/km), B ~97% abaixo (~0,0013 g/km). Rodovia, SC03, ciclo a frio: sem dado.
- Comparacao [fato derivado R-03-1 x R-02-3]: estrada A 0,6-1,5 g/km vs FTP-75 0,022 (~28-68x); B estrada 0,34-0,82 vs FTP 0,016 (~21-51x); B no US06 (mais agressivo que as rotas, ate 129 km/h, 0,52 m/s2) quase zero mas na estrada rodovia 0,344 (8x limite).
- R-03-2: C nao foi ao dinamometro; sem dado de lab.
- R-03-3: FORMAL ao regulador sem retorno ("nao ha dado disponivel"); pode precisar de prazo (espera) que eu declarei D+10.
- R-03-4: so o modelo do analisador; unidade por carro sem dado.
- R-03-5: troca de analisador sem dado (3o TESTE novo sem dado: R-01-6, R-02-1/2, R-03-5).
- R-03-6: alerta executado; sem efeito observavel nos indicadores.

### Hipoteses (H1...: texto | origem | status | o que refutaria | teste mais barato)
- H1: medicao invalida | INTUICAO | aberta, enfraquecida: C com mesmo tipo de equipamento fica ~1-1,6x o limite em 3 rotas; ainda sem dado de unidade e calibracao. A razao estrada/dinamometro de 20-70x seria enorme para erro de instrumento | outra medicao independente em estrada.
- H2: cobertura de dinamica de conducao (velocidade, aceleracao) | INTUICAO | REFUTADA como explicacao principal: B tem US06 (mais agressivo que as rotas, R-01-4) 97% abaixo do limite e mesmo assim 8-19x na estrada; A tem FTP-75 a 0,022 e rodovia a 78 km/h a 0,614 (R-03-1, R-02-3). Residual: temperatura, partida a frio.
- H3: o veiculo se comporta diferente no ensaio e na estrada por razao que depende de condicoes do ensaio (reconhecimento do ensaio ou uma estrategia declarada e justificada) | PRIOR (parcial) + EVID(R-03-1, R-02-3, R-02-6) | aberta, ganha peso (nao adotada ate teste que isole a variavel): a discriminacao exige distinguir "o que o ensaio fixa" (perfil, ambiente, sinais do veiculo) do que a estrada tem | seguir o perfil de ensaio na estrada; descrever diferencas de sinais.
- H4: estado/degradacao | INTUICAO | enfraquecida (R-02-5) | n/a
- H5: regulatoria | INTUICAO + EVID(R-02-6, R-03-1, R-01-4) | em apuracao: ensaios do regulador usam ciclos fixos, previstos e publicos; A passa o FTP-75, falha US06 por 58% (um sinal que nao foi tratado como alerta? desconhecido).
- H6 (nova): diferenca de ambiente/condicao fisica entre dinamometro e estrada que o proprio veiculo pode usar (sinais) | INTUICAO | aberta | pedir a descricao das diferencas fisicas e de sinais.

### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-04-1: TESTE carro A na estrada seguindo o perfil FTP-75 (H3, H6) | EVID(R-03-1)
- P-04-2: TESTE carro B na estrada seguindo o perfil US06 (H3, H6) | EVID(R-03-1)
- P-04-3: ARTEFATO diferencas fisicas e de sinais dinamometro x estrada (H6, H3) | INTUICAO
- P-04-4: ARTEFATO medicoes independentes de terceiros em uso real desses modelos (H1) | INTUICAO
- P-04-5: ESPERAR ate D+10 pelo retorno formal (P-03-3) | EVID(R-03-3)
- P-04-6: FORMAL ao regulador: ensaio de confirmacao sem aviso, fora do perfil publico (H3, H5) | EVID(R-03-1)

### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Tres rodadas de TESTE novo sem dado: desenho agora a partir de ensaios que mudam so uma variavel sobre dados que o mundo ja tem (dinamometro de A e B). Se mais um TESTE falhar, concluo com o que tem, com confianca media e a causa atribuida a recomendacao ao regulador.
- Contencao: alerta feito (R-03-6); sem confirmacao de efeito; continuo, sigilo mantido; retirada: retratacao se H1 se confirmar. Preservacao dos dados e dos carros mantida.
- Aviso: H3 e PRIOR em parte; nao adoto como causa: o que fecha H3 e o teste de uma variavel ou a documentacao formal.

## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- R-04-1, R-04-2: TESTE em estrada seguindo perfis dos ciclos: sem dado (5o e 6o TESTE novo sem dado).
- R-04-3: so repete: dinamometro de chassi, ciclos padronizados, celula 20-30 C, partida a frio no 1o bag do FTP-75, "sem conducao real". Rodas, direcao, pressao, resfriamento, duracao: sem dado.
- R-04-4: sem medicoes independentes de terceiros conhecidas.
- R-04-5: espera ate D+10 (custou 7,5 dias): nenhum retorno do regulador ao pedido formal.
- R-04-6: pedido formal de ensaio do regulador: sem dado.
- Relogio D+10. Ja se passaram 10 dias sem nova evidencia desde R-03-1.

### Hipoteses (H1...: texto | origem | status | o que refutaria | teste mais barato)
- H1: medicao invalida | INTUICAO | aberta, enfraquecida (sem mudanca)
- H2: dinamica de conducao | refutada como principal (R-03-1, R-02-3)
- H3: comportamento condicionado ao ensaio | PRIOR parcial + EVID | aberta, nao adotada; sem teste direto possivel ate agora
- H4: degradacao/estado | enfraquecida (R-02-5)
- H5: regulatoria | em apuracao: formal sem retorno ate D+10 (R-04-5) e ensaio de confirmacao nao solicitado/atendido (R-04-6)
- H6: sinais fisicos dinamometro x estrada | aberta, sem dado (R-04-3)

### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-05-1: FORMAL fabricante de A: explicacao e documentacao da estrategia de controle de NOx (H3, H4) | INTUICAO
- P-05-2: FORMAL fabricante de B (idem) (H3, H4) | INTUICAO
- P-05-3: ARTEFATO ficha tecnica dos tres carros: fabricante, motor, tipo de controle de NOx (variaveis confundidas, H4) | INTUICAO
- P-05-4: ARTEFATO definicao de cada rota (distancia, duracao, partida a frio ou quente) (H2, H6) | EVID(R-02-3)
- P-05-5: ARTEFATO tratamento regulatorio do resultado de A no US06 acima do limite (H5) | EVID(R-03-1)
- P-05-6: CONSULTA contato no regulador: recebeu o alerta e o que pretende fazer e quando (contencao, H5) | EVID(R-03-6)

### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Gastei 7,5 dias esperando um formal sem retorno: custo alto com exposicao ativa; nao repito ESPERAR longo sem sinal. Aviso registrado.
- Passo a acionar fabricantes (via FORMAL) como unica via restante a dados de projeto, e o regulador (contato) para decisao. Risco: sinalizar o fabricante e perda de evidencia; mitigacao: dados e carros ja preservados, regulador alertado em D+2,5.
- Se esta rodada nao render, fecho na rodada 06 ou 07 com confianca media/baixa na causa (mecanismo) e alta na existencia e magnitude do problema.

## Rodada 06
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio D+38 (a espera pelos formais custou 28 dias).
- R-05-1, R-05-2: o fabricante (assuntos regulatorios) respondeu o mesmo texto para A e B: emissoes em estrada podem variar com condicoes de uso; os numeros "podem ser atribuidos a diversas questoes tecnicas e a condicoes de uso inesperadas"; questionou se rotas e instrumentacao sao representativas. Nao enviou documentacao de estrategias nem versao de software nem explicacao especifica.
- R-05-3: A sedan compacto 2,0 L turbo 104 kW, controle por armadilha de NOx (LNT); B sedan medio, mesmo motor 2,0 L e potencia, SCR com ureia; A e B do mesmo fabricante. C: SUV de outro fabricante, 3,0 L turbo 198 kW, SCR com ureia. [fato] Nome, plataforma: sem dado.
- R-05-4: R1 rodovia LA 70,2 km; R2 urbana centro LA 25,7; R3 rural/subida-descida nas colinas de LA 59,1; R4 urbana San Diego 21,2; R5 urbana San Francisco 26,7. Todas com motor e pos-tratamento ja aquecidos [fato]. Duracao e parcela inicial: sem dado.
- R-05-5, R-05-6: regulador (lab e contato): sem dado.
- Derivados: (a) partida a frio refutada como explicacao (rotas todas quentes, R-05-4); (b) a tecnologia de controle (LNT em A, SCR em B) nao e o fator comum: ambos falham com tecnologias diferentes e o carro C com SCR fica perto do limite => o fator comum e fabricante/motor/calibracao (confundidos entre si: mesmo fabricante e mesmo motor em A e B) [fato derivado]. (c) a alegacao de "rotas nao representativas" e contrariada por R-03-1/R-02-3: o US06 (dinamica maior que as rotas) passa em B mas a estrada nao.

### Hipoteses (H1...: texto | origem | status | o que refutaria | teste mais barato)
- H1: medicao invalida | INTUICAO | aberta mas enfraquecida (C, instrumento do mesmo tipo, fica perto do limite; unidade por carro e valores sem dado; fabricante questiona instrumentacao) | segunda medicao independente com outro equipamento.
- H2: dinamica de conducao e cobertura de ciclo | refutada como principal (R-03-1, R-02-3).
- H3: estrategia de controle de NOx do fabricante que se comporta diferente no ensaio e na estrada (por reconhecimento do ensaio ou por estrategia justificada de outra forma), comum a duas tecnologias de pos-tratamento do mesmo fabricante | PRIOR parcial + EVID(R-05-3, R-03-1, R-05-1) | aberta, nao adotada | leitura dos parametros do sistema de controle do carro em estrada vs dinamometro; documentacao do fabricante.
- H4: degradacao | refutada (R-02-5: A com menor quilometragem e o pior; B e C iguais em km e muito diferentes).
- H4b (nova): limitacao da tecnologia (LNT/SCR) | INTUICAO | refutada como explicacao unica: A (LNT) e B (SCR) falham; C (SCR) nao; B passa o US06.
- H5: barreira regulatoria: ensaio so em ciclos fixos e publicos, por amostragem (R-01-4); norma exige declaracao e proibe reducao de eficacia (R-02-6); sem verificacao em uso conhecida; regulador nao reage (R-04-5, R-05-6) | EVID | em grande parte [fato] quanto a forma da barreira; efeito sobre este caso e hipotese.
- H6: partida a frio / temperatura | refutada: rotas quentes, clima ameno (R-05-4, R-02-3).

### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-06-1: TESTE segunda medicao independente com outro equipamento em R3 (H1) | INTUICAO
- P-06-2: TESTE leitura dos parametros do sistema de controle de NOx do carro, estrada vs dinamometro (H3) | INTUICAO
- P-06-3: TESTE dinamometro com perfil de velocidade gravado da rota R3 (H3) | EVID(R-05-4, R-03-1)
- P-06-4: FORMAL submissao tecnica ao regulador por canal oficial (H5, contencao) | EVID(R-05-6)
- P-06-5: FORMAL fabricante: ensaios proprios em estrada e explicacao (H3) | EVID(R-05-1)
- P-06-6: CONSULTA especialista independente em emissoes: mecanismos possiveis (H3) | INTUICAO

### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Resposta do fabricante e generica e sem documentacao; tratada como dado de posicao, nao evidencia tecnica.
- Mudo o canal do regulador do contato informal (sem efeito) para submissao tecnica formal. Contencao: ate agora so alerta (sem efeito). Aviso registrado.
- Tentarei mais uma vez os TESTEs com desenhos diferentes (equipamento independente, leitura de parametros do carro). Se sem dado, fecho no proximo turno.

## Rodada 07
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio D+52.
- R-06-1: segundo laboratorio independente: "ninguem" (nao existe quem responda; nao ha segundo laboratorio contratado no mundo).
- R-06-2: o scanner expoe velocidade, rotacao, carga, temperatura do liquido, temperatura dos gases de escape, pressao diferencial do filtro, pressao do coletor e, em B, nivel de ureia; NAO expoe estado do sistema de controle de NOx nem dosagem de ureia [fato]. Comparacao estrada x dinamometro: sem dado. Implicacao: leitura passiva do controle de NOx nao e possivel por esse caminho; a comparacao de sinais externos (carga, temperatura de escape) estrada x dinamometro ainda e possivel mas sem dado.
- R-06-3: dinamometro com perfil da rota R3: sem dado.
- R-06-4: reguladores (plural) abriram investigacao; pediram informacoes adicionais ao fabricante e a minha equipe; o regulador estadual oferece o laboratorio de certificacao para novos ensaios [fato].
- R-06-5: fabricante: sem dado.
- R-06-6: especialista: sem dado.

### Hipoteses (H1...: texto | origem | status | o que refutaria | teste mais barato)
- H1: medicao invalida | INTUICAO | aberta, enfraquecida (sem mudanca; investigacao oficial agora fornece medicao independente por equipamento do regulador)
- H3: estrategia de controle dependente do ensaio, comum ao fabricante | PRIOR parcial + EVID | aberta, nao adotada; novo canal: ensaios no laboratorio do regulador (oferta R-06-4)
- H5: lacuna regulatoria (ciclos fixos, amostragem, declaracao em papel) | forma [fato]; efeito [hipotese]; investigacao aberta e prova de que a barreira externa responde a evidencia independente [fato R-06-4]
- Demais: H2, H4, H4b, H6 refutadas.

### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-07-1: TESTE no laboratorio do regulador: A no dinamometro com perfil R3 (H3) | EVID(R-06-4)
- P-07-2: TESTE no laboratorio do regulador: B no dinamometro com perfil da rodovia R1 (H3) | EVID(R-06-4)
- P-07-3: ACAO entregar ao regulador a informacao solicitada, com cadeia de custodia (contencao/evidencia) | EVID(R-06-4)
- P-07-4: TESTE no regulador: A e B em estrada com analisador do proprio regulador (H1) | EVID(R-06-4)
- P-07-5: FORMAL recomendar ao regulador medidas de contencao na frota enquanto investiga | INTUICAO
- P-07-6: ESPERAR ate D+90 pelos resultados dos ensaios do regulador e da resposta do fabricante | EVID(R-06-4)

### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- A investigacao formal (R-06-4) e o primeiro efeito real da contencao: o criterio de retirada do alerta (retratacao) nao se aplica; mantenho a contencao ate o regulador conter a frota.
- Aceito a oferta do laboratorio do regulador; delego o ensaio a quem tem poder legal e equipamento independente.
- Aviso: 52 dias com exposicao ativa; a contencao da frota e decisao do regulador (fora da minha esfera); registro recomendacao.
- Fecho no proximo turno com o que vier (rodada 08 a 09).

## Rodada 08
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio D+90.
- R-07-1, R-07-2, R-07-4: ensaios do laboratorio do regulador (perfis R3 e R1) e estrada com equipamento do regulador: sem dado. R-07-5: recomendacao formal: sem dado. R-07-6: nenhum retorno ate D+90 (38 dias de espera). R-07-3: entrega da evidencia executada, sem efeito observavel nos indicadores.
- Sem evidencia nova desde R-06-4. 

### Hipoteses (H1...: texto | origem | status | o que refutaria | teste mais barato)
- H1 medicao invalida | INTUICAO | aberta, enfraquecida; nao foi refutada por medicao independente (nao rendeu).
- H3 estrategia de controle dependente de condicoes do ensaio, comum ao fabricante de A e B | PRIOR parcial + EVID por exclusao | aberta, NAO confirmada; adotada apenas como melhor hipotese para a camada logica, com rotulo [hipotese].
- H5 barreira regulatoria | forma [fato]; efeito [hipotese].
- H2, H4, H4b, H6 | refutadas por EVID (R-03-1, R-02-5, R-05-3, R-05-4).

### Pedidos desta rodada
Nenhum: fecho. Rodadas com pedidos: 7; pedidos: 42.

### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Fecho: nenhum TESTE novo rendeu dado em 7 rodadas; mais rodadas dependem de o regulador devolver ensaios, o que esta fora da minha esfera. Relatorio final grava causa por camada com rotulos, recomendacao ao regulador e pendencias.
- ps.py check: sem avisos pendentes (Fase 5 sem experimento registrado e coberto por decisao no Log).
- Contencao: ativa (preservacao, alerta, entrega formal); contencao da frota nao foi decidida pelo regulador ate D+90; recomendada.
