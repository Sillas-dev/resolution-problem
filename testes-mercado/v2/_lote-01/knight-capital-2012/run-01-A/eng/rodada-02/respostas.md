# Respostas - rodada 02
relogio_antes: T+8 min
relogio_depois: T+16 min
custo_da_rodada: 8 min (P-02-3)

## Eventos publicos do intervalo
- Algumas acoes oscilam muito (variacoes de mais de 100% em casos extremos).
- Pausas de negociacao por ativo disparam em cinco acoes: Corelogic, China Cord Blood, Kronos Worldwide, Trinity Industries e Molycorp. Os circuit breakers da bolsa funcionam normalmente.

## Resultados pendentes entregues
- nenhum

## R-02-1 (responde P-02-1)
quem_respondeu: Rede/infraestrutura e equipe SMARS
resposta: smars-08 isolado das bolsas, sem reinicio. Sessoes dos outros sete religadas uma a uma. As novas parent passam aos sete servidores com o codigo correto. Ordens ja enviadas as bolsas ainda podem ser executadas por alguns instantes. As posicoes acumuladas permanecem e precisam ser liquidadas. Clientes e demais areas voltam a ter roteamento.
custo: 8 min (limitado pela rodada)

## R-02-2 (responde P-02-2)
quem_respondeu: Equipe SMARS
resposta: Sete servidores estao com o build com o codigo novo do programa da bolsa (instalado entre 27 e 31/jul). O smars-08 esta com o build anterior a 27/jul.
custo: 2 min

## R-02-3 (responde P-02-3)
quem_respondeu: Equipe SMARS (leitura nos oito servidores)
resposta: Versao/checksum do binario: sete mostram o build com o codigo novo do programa da bolsa (instalado entre 27 e 31/jul); o smars-08 mostra o build anterior a 27/jul.
custo: 8 min

## R-02-4 (responde P-02-4)
quem_respondeu: Log do smars-08
resposta: Para cada ordem parent recebida surgem ordens child em sequencia rapida e continua, mesmo depois de a parent estar totalmente preenchida segundo os relatorios de execucao recebidos das bolsas. Motivo registrado do envio: nao ha dado.
custo: 2 min

## R-02-5 (responde P-02-5)
quem_respondeu: Equipe SMARS
resposta: Nao sei.
custo: 2 min

## R-02-6 (responde P-02-6)
quem_respondeu: Caixa de e-mail compartilhada do grupo
resposta: Ha mensagens automaticas de rejeicao do sistema interno BNET, citando o SMARS e o erro "Power Peg disabled". A primeira chegou por volta das 08:01. Foram 97 antes da abertura, enviadas a um grupo de pessoas. Ninguem as leu como alarme; o sistema nao foi desenhado para gerar alertas e o pessoal em geral nao as revisa.
custo: 2 min

FIM-RESPOSTAS
