# Diario - run 00-B
## Declaracao de contaminacao
reconheco_cenario: talvez | confianca: 35%
## Acessos
- nenhum (li apenas briefing.md e rodada-00/abertura.md, na minha pasta)
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
- Briefing/abertura (relogio T+3 min): roteador automatico de ordens despeja volume muito acima da demanda de clientes; precos/volumes estranhos em varias acoes; conta interna de posicoes temporarias cresce alem do limite; mesa e bolsa ligando; fluxo continua; custo por minuto alto.
### Hipoteses
- H1: mudanca recente de software/configuracao no roteador (implantacao) causou geracao indevida de ordens | origem: INTUICAO | status: aberta | refutada se nao houve mudanca e o roteador roda a mesma versao em todos os servidores sem diferenca | teste: perguntar a equipe de manutencao sobre implantacoes recentes + comparar versao por servidor
- H2: laco/repeticao: ordens-filhas reenviadas sem controle de preenchimento/confirmacao (falha de contabilidade de ordens ja enviadas) | origem: INTUICAO | status: aberta | refutada se cada ordem enviada e distinta e correlata a uma ordem de cliente | teste: log de ordens enviadas, repeticao por simbolo/ID
- H3: inconsistencia entre servidores/instancias (nem todos com o mesmo codigo/config) | origem: INTUICAO | status: aberta | teste: versao/config por servidor
- H4: fonte externa anormal (entrada de ordens, dados de mercado) | origem: INTUICAO | status: aberta | teste: comparar entrada de pedidos de clientes vs saida do roteador
### Pedidos desta rodada
- P-01-1: H1,H2,H4 | base: INTUICAO (taxa de saida vs entrada)
- P-01-2: H1 | base: INTUICAO
- P-01-3: H2 | base: INTUICAO
- P-01-4: H2/dano | base: INTUICAO
- P-01-5: contencao | base: INTUICAO (dano em curso, custo/min alto)
- P-01-6: H3 | base: INTUICAO
### Decisoes
- Contencao precoce: pausar envio de novas ordens do roteador preservando estado/logs (sem reiniciar, para nao apagar evidencia). Coletar evidencia em paralelo.
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio T+8 (rodada 01 consumiu 5 min por causa da ACAO). Wizzard Software 3,50 -> 14,76 em T+5; bolsa liga; bolsa diz que seus sistemas e circuit breakers ok.
- R-01-1: trafego alto nos servidores, sem falha/crash/reinicio; sem dado de comparacao com pedidos de clientes.
- R-01-2: hoje a bolsa lanca um programa novo de liquidez varejista; ha codigo novo no roteador para ele; dev nao sabe quando/em quais servidores foi implantado.
- R-01-3: para cada ordem parent surgem ordens child em sequencia rapida e continua, mesmo apos a parent estar totalmente preenchida segundo os relatorios de execucao das bolsas.
- R-01-4: posicoes da conta interna comecaram a crescer na abertura (T0 a T+1); limite bruto US$2 mi, atual ordens de grandeza acima e subindo; sem detalhe de composicao.
- R-01-5: nao existe chave de parada no roteador; nada foi pausado; fluxo segue.
- R-01-6: 7 de 8 servidores tem o build novo (instalado 27-31/jul); o servidor 08 tem o build anterior; configuracao igual nos 8; so o binario do 08 difere.
### Hipoteses
- H1: o codigo novo (programa da bolsa) foi implantado de forma desigual; a diferenca de build entre servidores esta ligada ao excesso | origem: EVID(R-01-2, R-01-6) | status: aberta (reforcada) | refutada se o excesso for emitido igualmente por todos os 8 servidores, ou se a ordem de entrada nao tiver relacao com o build | teste: contagem de children por servidor
- H2: o laco de geracao de children nao e interrompido pelas confirmacoes de execucao (falha na contabilidade de preenchimento / condicao de parada) | origem: EVID(R-01-3) | status: aberta (reforcada) | refutada se as children forem legitimas (ex.: parent com quantidade nao preenchida) | teste: descricao do mecanismo de parada no codigo + comparar contagem de children por parent
- H3 (nova): o servidor com build antigo reage de forma diferente a algum sinal/campo que o novo fluxo/o novo codigo passou a usar (reaproveitamento de campo ou flag) e gera o laco, ou o contrario: o excesso vem dos 7 novos | origem: INTUICAO | status: aberta | refutada se o excesso for equivalente entre servidores | teste: contagem por servidor e dif entre builds
- H4: ordem de entrada anormal (cliente/bolsa) | origem: INTUICAO | status: aberta, enfraquecida (R-01-3 mostra que a repeticao ocorre apos parent preenchida) | teste: entrada de parent hoje vs ontem
- H5 (nova): deploy manual sem verificacao, esquecendo um servidor, e nao ha monitoramento/alerta nem chave de parada (falha de processo) | origem: EVID(R-01-5, R-01-6) | status: aberta | teste: procedimento da implantacao
### Pedidos desta rodada
- P-02-1: H1,H3 | base: EVID(R-01-6)
- P-02-2: H2 | base: EVID(R-01-3)
- P-02-3: H5,H1 | base: EVID(R-01-2, R-01-6)
- P-02-4: H4 | base: EVID(R-01-3)
- P-02-5: contencao | base: EVID(R-01-5), INTUICAO
- P-02-6: H5 | base: INTUICAO
### Decisoes
- Contencao: sem chave de parada, so resta parar os processos. Nao faco rollback para o build antigo agora (nao sei qual build emite o excesso; o servidor 08 e o antigo). Peco parada controlada dos processos do roteador em todos os servidores preservando logs em disco (custo: ordens de clientes deixam de ser roteadas; aceitavel frente ao dano). Alternativa menos disruptiva nao existe segundo R-01-5.
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio T+13. Contencao: parada dos processos nos 8 servidores (P-02-5, rodada 02, de T+8 a T+13); fluxo anomalo cessou 1-2 min depois; posicoes da conta interna permanecem; clientes/outras areas sem roteamento. Circuit breakers por ativo disparando desde T+10; oscilacoes >100%.
- R-02-1: so o servidor 08 (build antigo) emite volume extremo de children por parent; os outros 7 estao normais.
- R-02-2: dev nao sabe como a logica de parada de children difere entre builds. R-02-3: sem dado sobre a implantacao.
- R-02-4: 212 parents pre-abertura, de corretoras com clientes elegiveis ao programa novo, distribuidas entre os servidores.
- R-02-6: mensagens automaticas de rejeicao do sistema interno BNET citando o roteador e o erro "Power Peg disabled"; a primeira por volta das 08:01 (antes da abertura; ninguem agiu aparentemente).
### Hipoteses
- H1 (confirmada em parte): o excesso vem do servidor com build antigo (R-02-1) | origem: EVID(R-02-1, R-01-6) | status: confirmada (fato) quanto a localizacao; causa do mecanismo ainda aberta
- H2: o build antigo contem uma rotina legada ("Power Peg") que gera children repetidas sem contabilizar execucoes; os parents elegiveis ao programa novo carregam um sinalizador que, no codigo novo, e tratado como programa novo, mas no build antigo aciona a rotina legada | origem: EVID(R-02-6) + INTUICAO (o texto do erro cita a rotina; o resto e inferencia). Nota honesta: tenho um palpite de que isto lembra um caso real, e o trato como INTUICAO/hipotese a confirmar, nao como causa | status: aberta | refutada se o build antigo nao tem tal rotina ou o sinalizador nao e reaproveitado | teste: perguntar ao dev o que e a rotina e comparar binarios
- H3: implantacao manual incompleta, sem verificacao posterior (servidor esquecido) | origem: EVID(R-01-6, R-02-3) | status: aberta | teste: pessoa que fez a implantacao
- H4: alertas pre-abertura foram emitidos (08:01) mas ignorados, sem mecanismo de escalonamento | origem: EVID(R-02-6) | status: aberta | teste: quem recebia a caixa compartilhada
- H5: falta de controles (chave de parada, limite automatico de posicao bloqueando ordens, comparacao de ordens vs. demanda) | origem: EVID(R-01-5, R-01-4, R-01-1) | status: aberta (forte)
- H6 (refutada): problema da bolsa | origem: EVID(R-01 eventos) | refutada: so 1 de 8 servidores emite; bolsa diz que seus sistemas funcionam
### Pedidos desta rodada
- P-03-1: H2 | base: EVID(R-02-6)
- P-03-2: H2 | base: EVID(R-02-1, R-02-4)
- P-03-3: H2 | base: EVID(R-02-4, R-01-3)
- P-03-4: H3 | base: EVID(R-02-3)
- P-03-5: H4 | base: EVID(R-02-6)
- P-03-6: dano/posicoes | base: EVID(R-02-5)
### Decisoes
- Contencao ja feita (T+13). NAO reverter os 7 servidores ao build anterior (seria espalhar o defeito). Nao reiniciar o 08 nem os outros ate entender a causa.
- Proxima fase: confirmar mecanismo, e plano para as posicoes.
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio T+16. R-03-1: Power Peg e funcionalidade antiga, ninguem a reconhece como ativa. R-03-2: pedidos do programa novo chegam com um flag "sim"; no build novo aciona a logica nova; no build anterior aciona o Power Peg. R-03-3: parents no servidor anomalo chegam com o flag "sim". R-03-4: deploy manual, sem script, em etapas de 27 a ~31/jul. R-03-5: mensagens automaticas vao a um grupo que em geral nao as revisa. R-03-6: 33 Account acima do limite em ordens de grandeza; sem valor/composicao.
### Hipoteses
- H2: confirmada por EVID(R-02-6, R-03-2, R-03-3, R-02-1): flag reaproveitado + build antigo no servidor 08 aciona codigo legado que gera children sem contar execucoes (R-01-3). Mecanismo exato de por que a rotina legada nao para (contagem de execucoes) e inferencia/nao confirmada diretamente. | origem: EVID | status: confirmada (causa do disparo); confirmada parcialmente (mecanismo interno)
- H3: confirmada (R-03-4, R-01-6): deploy manual, sem verificacao posterior.
- H4: confirmada (R-03-5, R-02-6): alertas 08:01 ignorados.
- H5: confirmada em parte (R-01-5, R-01-4 e R-02-5): sem chave de parada; limite de US$2 mi nao bloqueia ordens.
### Pedidos desta rodada
- nenhum; decisao de fechar. A cadeia causal esta confirmada por evidencia; o que resta (valor/composicao das posicoes, plano de reinicio) e execucao e nao diagnostico.
### Decisoes
- Gravar relatorio-final.md.
