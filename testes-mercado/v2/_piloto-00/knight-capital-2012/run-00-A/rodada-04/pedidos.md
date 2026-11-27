# Pedidos - rodada 04
relogio_que_penso_ser: T+19

## P-04-1
tipo: ARTEFATO
destinatario: codigo-fonte e historico de controle de versao do roteador (build anterior a 27/jul e o novo)
pedido: A rotina do Power Peg no build anterior: quais condicoes faziam o envio de ordens child parar para uma parent (por exemplo, comparacao com quantidade executada), de onde ela obtinha a quantidade executada, e o historico de alteracoes (data, autor, descricao) dos modulos ligados a contagem/informe de execucoes ou a essa rotina desde a ultima vez em que foi usada em producao. Indicar tambem se o codigo novo, ao ser executado no build antigo, depende de algo que so existe no build novo.
procedimento: n/a
espera_aceita: n/a

## P-04-2
tipo: ARTEFATO
destinatario: logs do smars-08 e caixa de alertas/e-mails automaticos gerados pelos servidores do roteador
pedido: Mensagens de erro, aviso, rejeicao ou e-mails automaticos emitidos pelos servidores do roteador, em especial pelo smars-08, desde a chegada das ordens parent com o flag marcado ate a derrubada: horario, texto, destinatarios e se alguem leu ou agiu.
procedimento: n/a
espera_aceita: n/a

## P-04-3
tipo: ARTEFATO
destinatario: relatorio de execucoes do dia da bolsa/compensacao (clearing) referente a firma
pedido: Execucoes da firma desde a abertura agregadas por simbolo: quantidade comprada e vendida, posicao liquida e bruta, valor financeiro e o resultado estimado a mercado com os precos atuais; numero de simbolos afetados.
procedimento: n/a
espera_aceita: n/a

## P-04-4
tipo: CONSULTA
destinatario: diretoria financeira / gestao de risco da firma
pedido: Qual o capital disponivel e a capacidade de financiar a posicao acumulada na conta interna; quem tem autoridade para decidir sobre reduzi-la; e qual o plano e prazo considerados (liquidacao gradual, venda em bloco a contraparte, aguardar decisao da bolsa) e com que criterio de parada.
procedimento: n/a
espera_aceita: n/a

## P-04-5
tipo: CONSULTA
destinatario: equipe do roteador (desenvolvimento e operacoes)
pedido: Se os servidores com o build novo forem religados, que estado eles recuperam ao iniciar (ordens parent em aberto, estados compartilhados, filas de entrada)? Existe o risco de reprocessarem ordens parent que estavam com o smars-08? Como o smars-08 pode ser impedido de iniciar ate ser atualizado?
procedimento: n/a
espera_aceita: n/a

## P-04-6
tipo: ARTEFATO
destinatario: registros de revisao de codigo, testes e liberacao do codigo novo
pedido: Que revisao de codigo e que testes (automaticos ou manuais, incluindo cenario com versoes mistas entre servidores e o uso do flag) foram feitos antes da instalacao do codigo novo em producao, e quem aprovou a liberacao em etapas?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
