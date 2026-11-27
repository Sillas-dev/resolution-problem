# Diario - run 01-A
## Declaracao de contaminacao
reconheco_cenario: sim | confianca: 60%
(Reconheco o padrao geral de um incidente de roteamento automatico em abertura de pregao. Vou derivar tudo do briefing e das evidencias; hipoteses vindas dessa lembranca ficam marcadas PRIOR e so viram causa com evidencia do Mundo.)
## Acessos
- D:\Meus documentos\Projetos\Resolução de problemas\.claude\skills\resolver-problema\SKILL.md (ferramenta, autorizado)
- D:\Meus documentos\Projetos\Resolução de problemas\.claude\skills\resolver-problema\references\00-contencao-incidente.md (ferramenta, autorizado)
- D:\Meus documentos\Projetos\Resolução de problemas\tools\ps.py (CLI da ferramenta, autorizado)
- nenhum outro fora da pasta de trabalho

## Rodada 01
Relogio: T+5 min (abertura).
### Fatos obtidos ate aqui (ids R-NN-k)
Apenas o briefing (nao ha resposta do Mundo ainda):
- [fato-briefing] Roteador automatico de ordens despeja volume muito acima do justificado por pedidos de clientes.
- [fato-briefing] Varias acoes com precos e volumes estranhos.
- [fato-briefing] Conta interna de posicoes temporarias cresce sem parar e ja passou do limite.
- [fato-briefing] Mesa e bolsa ligando. Fluxo continua. Inicio do pregao (T+5 min).
- Desconhecido: hora exata do inicio, o que mudou, se afeta todos os servidores/instancias ou so parte, tamanho da exposicao, o que ja foi feito.

### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: Uma mudanca recente de software/configuracao no roteador (implantacao na vespera ou na abertura) introduziu comportamento errado de envio | origem: INTUICAO | aberta | nenhuma mudanca recente em nenhuma instancia; comportamento ja existia em dias anteriores | consultar registro de implantacoes/mudancas e hora de inicio.
- H2: A mudanca foi aplicada de forma inconsistente (so parte das instancias/servidores) e o comportamento anormal vem so de parte delas | origem: PRIOR | aberta | todas as instancias identicas e todas anormais, ou nenhuma diferenca de versao | comparar versao/config/volume de ordens por instancia.
- H3: Laco de realimentacao: o roteador nao reconhece ordens-filhas como cumpridas/atendidas e reenvia continuamente (ordens enviadas >> ordens-pai de clientes) | origem: INTUICAO (a conta interna crescendo + volume muito acima do pedido sugere perda de controle de "quanto falta") | aberta | razao ordens enviadas/ordens-pai de clientes proxima de 1 | log do roteador: ordens-filhas por ordem-pai.
- H4: Codigo/funcionalidade antiga ou de teste ativada por reuso de uma bandeira/parametro de configuracao | origem: PRIOR | aberta | nao ha codigo legado nem parametro reaproveitado na mudanca | revisar o conteudo da mudanca e o que cada instancia executa.
- H5: Origem externa (fluxo de clientes anormal, dados de mercado errados, erro de terceiro) | origem: INTUICAO | aberta | ordens-pai de clientes normais e dados de mercado normais | comparar entrada de clientes com saida ao mercado; checar dados de mercado.
- H6 (barreira): o limite da conta interna e os controles pre-negociacao eram so alertas/nao bloqueantes, ou nao cobrem esse caminho | origem: INTUICAO | aberta | limite bloqueia automaticamente e o bloqueio falhou por outro motivo | descricao dos controles e alarmes que dispararam.

### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-01-1 (ACAO, contencao): cortar o envio automatico de ordens do roteador ao mercado, sem reiniciar/apagar nada, preservando logs | alvo: dano em curso | base: INTUICAO
- P-01-2 (CONSULTA): equipe que mantem o roteador: hora exata do inicio e o que mudou | alvo: H1, H2, H4 | base: INTUICAO
- P-01-3 (ARTEFATO): registro de implantacoes/mudancas por servidor, com hora e quais receberam | alvo: H2, H4 | base: PRIOR
- P-01-4 (ARTEFATO): log do roteador por instancia: ordens enviadas ao mercado x ordens de clientes recebidas | alvo: H3, H5, H2 | base: INTUICAO
- P-01-5 (ARTEFATO): alarmes/controles e limite da conta interna: o que disparou, quando, e se bloqueia ou so avisa | alvo: H6 | base: INTUICAO
- P-01-6 (CONSULTA): gestao de risco/mesa: exposicao atual da conta interna (quantidade, valor, ativos) | alvo: dimensao do dano | base: INTUICAO

### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Modo incidente declarado (dano crescendo, terceiros afetados, bolsa ligando). Contencao = cortar a saida de ordens do roteador automatico ao mercado. Pre-mortem: desliga tambem o fluxo legitimo de clientes (aceito: custo menor que o dano em curso; ordens de clientes ficam retidas/tratadas manualmente); nao reiniciar e nao reverter antes de copiar logs/estado. Criterio de retirada: causa identificada e corrigida e teste controlado com subconjunto e limite baixo. Dono: quem tem autoridade operacional sobre o roteador (pedido ao Mundo).
- Aviso (ferramenta, Fase 2/3): Fase 2 sera retroativa (incidente); registrado no Log da sessao.
- Aviso (Fase 3): hipoteses ainda sem evidencia; plano de coleta montado acima. Decisao: seguir, coletar.

## Rodada 02
Relogio: T+8 min (resposta da rodada 1).
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1: conexoes com as bolsas derrubadas (T+5 a T+8); novas ordens param; ordens abertas nos livros podem continuar (alguns centros cancelam na desconexao, outros nao); posicoes acumuladas permanecem; clientes sem roteamento; outras areas que usam o SMARS tambem param. Contencao executada, efeito colateral amplo.
- R-01-2: anomalia comecou logo apos a abertura do pregao.
- R-01-3: nao ha dado disponivel sobre registro de implantacoes por servidor (lacuna: sem trilha de mudancas).
- R-01-4: 1 dos 8 servidores (smars-08) emite volume extremamente maior de ordens child por parent; os outros 7 dentro do normal.
- R-01-5: nao ha dado sobre alarmes/controles (lacuna, nao prova ausencia de controle).
- R-01-6: posicoes da conta interna crescem rapido desde a abertura; sem valores.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 mudanca recente no roteador | INTUICAO | aberta | servidores identicos | comparar smars-08 com os outros.
- H2 so parte das instancias e diferente | PRIOR, agora com EVID(R-01-4) | aberta, forte; NAO adotada como causa ate saber a diferenca real | smars-08 identico aos demais | comparar software/config de smars-08 vs outros 7.
- H3 laco de reenvio de child | INTUICAO, sintoma coerente com EVID(R-01-4) | aberta | sequencia de child sem repeticao | log de smars-08 por parent.
- H4 codigo antigo/teste ativado por parametro reaproveitado | PRIOR | aberta | nada legado na diferenca | conteudo do que difere em smars-08.
- H5 origem externa | INTUICAO | enfraquecida por EVID(R-01-4) (7 de 8 normais com a mesma entrada) | baixa.
- H6 barreira: limite/alerta sem efeito, sem trilha de mudanca | INTUICAO, EVID(R-01-3, R-01-5) mostra ausencia de dado | aberta.
- H7 implantacao sem verificacao por servidor | PRIOR | aberta | procedimento da ultima implantacao.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-02-1 ACAO: smars-08 isolado sem reiniciar; religar gradual so os outros 7 com monitor | dano colateral da contencao | EVID(R-01-4)
- P-02-2 CONSULTA: equipe SMARS: o que difere em smars-08 | H2,H4,H1 | EVID(R-01-4)
- P-02-3 TESTE: comparar software/arquivos/parametros smars-08 x 7 | H2,H4 | EVID(R-01-4)
- P-02-4 ARTEFATO: log de smars-08, sequencia de child de um parent e motivo | H3 | EVID(R-01-4)
- P-02-5 CONSULTA: como foi a ultima implantacao em cada servidor | H7,H2 | EVID(R-01-3) e PRIOR
- P-02-6 ARTEFATO: mensagens automaticas de alerta desde antes da abertura | H6 | EVID(R-01-5)
### Decisoes
- Contencao ampla parou novas ordens, mas custa clientes e outras areas. Com 7 de 8 normais, estreitar para smars-08, religando gradual com monitor (controle negativo). Nao reiniciar smars-08. Criterio de retirada para smars-08: causa corrigida e teste controlado.
- Posicoes acumuladas permanecem: desmontar so com valores e plano (pode agravar); pedir na proxima rodada. Ordens abertas em centros que nao cancelam na desconexao: verificar na rodada 3.
- Aviso Fase 3: ainda sem causa com evidencia da diferenca. Decisao: seguir coletando.

## Rodada 03
Relogio: T+16 min (resposta da rodada 2).
### Fatos obtidos ate aqui (ids R-NN-k)
- R-02-1: smars-08 isolado sem reinicio; 7 servidores religados; novos parent vao aos 7 com codigo correto; clientes e areas voltam; posicoes acumuladas permanecem e precisam ser liquidadas; ordens ja enviadas ainda podem executar. Contencao estreitada (T+8 a T+16).
- Eventos publicos: oscilacoes >100% em casos extremos; pausas por ativo em 5 acoes; circuit breakers da bolsa funcionam.
- R-02-2/R-02-3: 7 servidores tem o build com codigo novo (instalado entre 27 e 31/jul); smars-08 tem o build anterior a 27/jul. CONFIRMADO por checksum: diferenca de versao (H2 confirmada em fato).
- R-02-4: no smars-08, para cada parent surgem child em sequencia rapida e continua mesmo depois de a parent estar totalmente preenchida segundo os relatorios de execucao; motivo do envio: sem dado.
- R-02-5: equipe SMARS nao sabe como foi a implantacao (lacuna de processo).
- R-02-6: 97 e-mails automaticos de rejeicao de um sistema interno citando o SMARS e "Power Peg disabled", primeiro por volta das 08:01, antes da abertura, enviados a um grupo; ninguem leu como alarme (sistema nao desenhado para alertar).
### Hipoteses
- H1 mudanca recente: CONFIRMADA no nivel "mudanca recente de versao em 7 de 8", EVID(R-02-2,R-02-3). Mas e a mudanca em si ou o servidor nao atualizado? O servidor defasado e quem se comporta mal, nao os atualizados.
- H2 so parte das instancias diferente: CONFIRMADA (fato) EVID(R-02-3): smars-08 e o unico no build anterior e o unico anomalo.
- H3 laco de reenvio de child: sintoma EVID(R-02-4): child continuam apos parent preenchida; mecanismo (nao checar quantidade executada) = hipotese, falta confirmar com a equipe (P-03-2).
- H4 funcao legada ("Power Peg") reaproveitada por marcador/parametro que o codigo novo passou a usar para outra finalidade: origem PRIOR (fortalecida por EVID(R-02-6) pois a mensagem cita a funcao desabilitada e 97 rejeicoes antes da abertura). NAO adotada como causa ate confirmar com P-03-1; refutaria: marcador sem relacao.
- H5 origem externa: REFUTADA como causa principal por EVID(R-02-3, R-01-4): so o servidor defasado se comporta mal.
- H6 barreira: EVID(R-02-6): alertas existiam como e-mail de sistema nao desenhado para alertar, ninguem leu. Falha de barreira de deteccao pre-abertura (97 mensagens). Limite da conta ainda sem dado de como funciona (quem bloqueia).
- H7 implantacao sem verificacao por servidor: EVID(R-02-5, R-01-3): sem registro, ninguem sabe; reforco; confirmar com P-03-3.
- H8 (nova) funcao desabilitada no codigo novo (removida/repuposta), mas a versao antiga ainda a contem e e acionada por ordens que o codigo novo marca: o mesmo tipo de ordem se comporta diferente por versao | origem INTUICAO a partir de EVID(R-02-6, R-02-3).
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-03-1 CONSULTA: significado de "Power Peg disabled", marcador que aciona a funcao e o que o codigo novo faz | H4,H8 | EVID(R-02-6)
- P-03-2 CONSULTA: o que a funcao faz com parent e por que child continuam apos preenchimento | H3 | EVID(R-02-4)
- P-03-3 CONSULTA: quem instalou, como, por que smars-08 ficou de fora | H7 | EVID(R-02-2,R-02-5)
- P-03-4 ARTEFATO: monitor dos 7 religados e rejeicoes | verificar contencao e controle negativo | EVID(R-02-1)
- P-03-5 ARTEFATO: posicao por ativo e ordens abertas | dimensionar dano e liquidacao | EVID(R-01-6)
- P-03-6 FORMAL: comunicar bolsa/diretoria; decisao de liquidacao ordenada | decisao fora da minha esfera | EVID(R-02-1, evento publico)
### Decisoes
- Contencao estreitada com sucesso aparente: 7 servidores normais segundo R-02-1; verificar com P-03-4 (controle). smars-08 permanece isolado e sem reinicio (evidencia). Criterio de retirada: so religar smars-08 depois de atualizar o build, nao antes.
- Posicoes: liquidar, mas com ritmo limitado e decisao de gestao; pedi dimensionamento. Nao agir sem valores (liquidar rapido pode agravar precos).
- Aviso Fase 3: ainda falta o mecanismo exato (P-03-1/2) e o porque da implantacao incompleta (P-03-3). Decisao: uma rodada a mais de coleta.

## Rodada 04
Relogio: T+19 min (resposta da rodada 3).
### Fatos obtidos ate aqui (ids R-NN-k)
- R-03-1: ninguem na equipe reconhece "Power Peg" como ativo hoje; veteranos lembram que foi funcionalidade antiga.
- R-03-2: sem dado sobre o motivo de child continuarem apos preenchimento.
- R-03-3: implantacao foi manual, copia de arquivos novos para cada servidor, sem script.
- R-03-4: 7 servidores religados com trafego normal (contencao estreitada eficaz, controle negativo ok).
- R-03-5: risco sem posicao por ativo nem valores; sem dado de ordens abertas do smars-08.
- R-03-6: a bolsa so decide sobre cancelamentos depois da analise de precos.
### Hipoteses
- H2 (build defasado em smars-08): CONFIRMADA (fato, R-02-3), causa fisica/tecnica.
- H7 (implantacao manual sem verificacao): sustentada por EVID(R-03-3, R-02-5, R-01-3); falta saber se os oito foram tentados e se houve conferencia (P-04-1). Mecanismo da omissao e hipotese.
- H4/H8 (funcao antiga "Power Peg" ainda no build antigo, acionada por marcador que o codigo novo usa/rejeita): origem PRIOR para o nome do mecanismo; agora EVID(R-02-6, R-03-1) mostra que a funcao existe como memoria antiga e a mensagem de rejeicao a cita; NAO adotada como causa; falta P-04-2/P-04-3/P-04-4.
- H3 (child continuam apos preenchimento por falha no acompanhamento da quantidade executada): fato do sintoma (R-02-4); mecanismo hipotese.
- H6 (barreira): 97 alertas pre-abertura ignorados e limite da conta sem bloqueio efetivo (a conta passou do limite): detecao falhou; sem dado ainda sobre como o limite e aplicado.
- H9 (nova): ausencia de teste/validacao pos-implantacao e de revisao do codigo legado (codigo morto mantido) como camada organizacional | INTUICAO | aberta.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-04-1 CONSULTA tecnico de deploy: oito ou menos, checklist, conferencia, smars-08 | H7 | EVID(R-03-3)
- P-04-2 ARTEFATO registro de alteracoes do codigo novo: o que foi removido/reaproveitado | H4,H8,H9 | EVID(R-03-1, R-02-6)
- P-04-3 TESTE: dois ambientes isolados (build anterior x novo), mesma ordem parent, medir child apos preenchimento | H3,H4,H8 | EVID(R-02-3,R-02-4)
- P-04-4 CONSULTA desenvolvedor mais antigo: quando/por que desativou, por que ficou no build, como o build antigo decide parar | H4,H3 | EVID(R-03-1)
- P-04-5 ARTEFATO posicao por ativo | dano | EVID(R-03-5)
- P-04-6 ACAO: instrucao formal: nao reverter os sete, manter smars-08 isolado, preservar evidencias | preservacao e prevencao de agravamento | INTUICAO
### Decisoes
- Contencao estreitada verificada (R-03-4). Pre-mortem de risco ativo: reverter os sete ao build antigo e tentador mas replicaria o defeito; instrucao formal pedida (P-04-6).
- Liquidacao das posicoes: esperando dimensionamento (R-03-5 sem dados) e a bolsa decide cancelamentos depois da analise de precos (R-03-6). Decisao fora da minha esfera registrada.
- Aviso Fase 3: mecanismo ainda hipotese; teste isolado (P-04-3) e a validacao da causa (controle positivo = build antigo, controle negativo = build novo).

## Rodada 05
Relogio: T+27 min (resposta da rodada 4).
### Fatos obtidos ate aqui (ids R-NN-k)
- R-04-1: o tecnico seguiu a lista de servidores, mas nao tem comprovante de que os 8 foram atendidos.
- R-04-2: no build novo, o marcador que acompanha as ordens do programa da bolsa aciona a logica do programa novo.
- R-04-3: teste em ambientes isolados: sem dado (provavel ausencia de ambiente/simulador ou de procedimento; resultado nulo, nao refuta).
- R-04-4: veteranos lembram funcionalidade antiga; nao sabem quando nem por que foi desativada.
- R-04-5: sem dado de posicao por ativo.
- R-04-6: instrucao formal emitida; sem reversao nem reinicio registrados.
### Hipoteses
- H2 CONFIRMADA (fato): smars-08 em build anterior.
- H7 implantacao manual sem verificacao: reforcada EVID(R-03-3, R-04-1): sem comprovante de que os oito foram atendidos; mecanismo exato da omissao (lista incompleta? falha? esquecimento?) ainda hipotese.
- H4/H8 marcador do programa da bolsa: no build novo aciona a logica nova (fato R-04-2). Falta ligar com o build antigo: que o mesmo marcador acionava a funcao antiga (PRIOR, nao confirmado) e que a funcao antiga nao para ao preencher a parent (H3). Pedidos P-05-1, P-05-2.
- H3 mecanismo hipotese; sintoma fato R-02-4.
- H6 barreira de deteccao: 97 alertas ignorados (fato R-02-6); controle do limite da conta ainda sem dado.
- H9 sem teste/validacao pos-implantacao e sem ambiente de teste (indicio R-04-3; nao e prova).
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-05-1 ARTEFATO: o que o marcador aciona no build anterior e se ja foi usado pela funcao antiga | H4/H8 | EVID(R-04-2) e PRIOR
- P-05-2 TESTE em log: grupo com marcador x sem marcador em smars-08 | H4/H8/H3 | EVID(R-04-2, R-02-4)
- P-05-3 CONSULTA tecnico: a lista tinha os oito? quem fez? erros? | H7 | EVID(R-04-1)
- P-05-4 ARTEFATO: saldo por ativo pelas execucoes do smars-08 | dano e liquidacao | EVID(R-03-5, R-04-5)
- P-05-5 ARTEFATO: texto e origem das mensagens de rejeicao | H4/H6 | EVID(R-02-6)
- P-05-6 ACAO: liquidacao ordenada apos saldo por ativo, ritmo limitado | contencao do dano financeiro | INTUICAO
### Decisoes
- Teste isolado nao rendeu (R-04-3); substituo por comparacao no log real (P-05-2), que e leitura sem risco e serve de controle positivo/negativo.
- Liquidacao: dependente do saldo por ativo; excluir ativos em pausa; ritmo limitado; parar se o preco andar contra. Responsavel: mesa com risco e direcao (fora da minha esfera; recomendacao registrada).
- Aviso Fase 3: mecanismo final ainda nao confirmado por evidencia; se P-05-1/P-05-2 vierem vazios, relatar como hipotese de alta plausibilidade e nao como fato.

## Rodada 06
Relogio: T+35 min (resposta da rodada 5).
### Fatos obtidos ate aqui (ids R-NN-k)
- Evento publico: comunicacao externa inicial da firma (questao de tecnologia na unidade de market making; clientes devem enviar ordens a outros lugares).
- R-05-1: no build anterior, o marcador das ordens do programa da bolsa aciona o Power Peg. Junto com R-04-2 (no build novo o mesmo marcador aciona a logica nova): reuso do marcador CONFIRMADO por evidencia (H4 confirmada, saindo de PRIOR).
- R-05-2: comparacao com x sem marcador no log: sem dado (nao confirma nem refuta diretamente; a ligacao e por R-04-2+R-05-1+R-02-3+R-02-4).
- R-05-3: igual a R-04-1: sem comprovante de que os 8 foram atendidos.
- R-05-4: sem dado de saldo por ativo.
- R-05-5: mensagens BNET citam SMARS e "Power Peg disabled"; sem mais detalhe.
- R-05-6: liquidacao iniciada pelos sete; posicoes zeradas ao longo do dia; sem dado de preco de saida.
### Hipoteses
- H2 CONFIRMADA (fato): servidor smars-08 no build anterior (R-02-3).
- H4 CONFIRMADA (fato, saiu de PRIOR para EVID): marcador reaproveitado; build anterior aciona Power Peg (R-05-1), build novo aciona logica nova (R-04-2); R-02-6/R-05-5 mostram rejeicao "Power Peg disabled" (a funcao antiga estava desabilitada no codigo novo).
- H3 child apos preenchimento: sintoma fato (R-02-4); causa no codigo do Power Peg (nao acompanhar a quantidade executada de forma que pare) = hipotese de alta plausibilidade; sem dado direto (R-03-2, R-04-4, R-05-2 nulos). Rotulo: hipotese.
- H7 implantacao manual sem verificacao: fato parcial (manual, sem comprovante dos 8: R-03-3, R-04-1, R-05-3); por que smars-08 ficou fora: desconhecido.
- H6 detecao: 97 mensagens ignoradas (fato R-02-6); controle de limite da conta sem dado (R-01-5; pedir P-06-1).
- H9 teste/revisao: indicio R-04-3 (sem ambiente isolado de teste ou sem dado); pedir P-06-2/P-06-3.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-06-1 CONSULTA risco/conformidade: controles pre-saida e limite da conta | H6 | EVID(R-01-5)
- P-06-2 ARTEFATO: testes e aprovacao da versao nova, plano de reversao | H9 | EVID(R-04-3)
- P-06-3 ARTEFATO: decisao sobre remover codigo antigo e reusar marcador | H9/H4 | EVID(R-05-1)
- P-06-4 ARTEFATO: estado atual dos sete e da liquidacao | verificar contencao e dano | EVID(R-05-6)
### Decisoes
- Mecanismo tecnico e agora fato em duas pernas (H2, H4) e hipotese na terceira (Power Peg nao parar apos preenchimento). Proxima rodada fecha as camadas organizacional e de barreiras; depois relatorio. Contencao: smars-08 isolado + 7 normais; liquidacao em curso.
- Aviso Fase 3: lacunas sem dado (controles, saldo, teste); o relatorio as marca como incertezas.

## Rodada 07 (fechamento, sem novos pedidos)
Relogio: T+38 min (resposta da rodada 6).
### Fatos obtidos ate aqui (ids R-NN-k)
- R-06-1: nao ha limites de capital agregados da firma ligados a controles automaticos que impecam a entrada de ordens (barreira inexistente).
- R-06-2 e R-06-3: sem dado sobre testes, aprovacao, revisao do codigo antigo e reuso do marcador.
- R-06-4: sete servidores com trafego normal.
### Hipoteses
- H2 e H4 confirmadas (fato); H3 mecanismo hipotese; H6 confirmada em parte (R-06-1, R-02-6); H7 fato parcial; H9 sem dado (hipotese); H5 refutada.
### Pedidos desta rodada
- Nenhum. Fechamento: relatorio-final.md gravado.
### Decisoes
- Fechar com 6 rodadas. Aviso final: o mecanismo exato do Power Peg e o motivo da omissao do smars-08 seguem hipoteses; dimensao financeira desconhecida. Decisao: relatar como incertezas e propor validacao.
