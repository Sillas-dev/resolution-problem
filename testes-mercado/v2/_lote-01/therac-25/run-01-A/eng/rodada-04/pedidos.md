# Pedidos - rodada 04
relogio_que_penso_ser: D+5

## P-04-1
tipo: TESTE
destinatario: o fisico medico, a manutencao e a operadora, na maquina bloqueada, sala vazia, com detector que nao sature (faixa de dose alta ou filmes) alem do detector independente
pedido: Delimitar o gatilho da falha e quantificar a dose: contar em quantas tentativas ocorre o MALFUNCTION 54 e a dose alta em cada condicao, e medir a dose entregue sem saturar o detector.
procedimento: Partir do mesmo estado inicial. Cada condicao com 20 repeticoes: (1) operadora, sequencia da sessao (digitar "x" no campo de modo, subir com a seta, trocar para "e", Return varias vezes, "B") no ritmo habitual; (2) mesma sequencia o mais rapido possivel; (3) mesma sequencia por outro operador no ritmo dele; (4) mesma sequencia, mas esperando 10 segundos depois do ultimo Return antes de apertar "B"; (5) corrigir outro campo (nao o de modo) do mesmo jeito; (6) digitar "e" direto mas o mais rapido possivel. Para cada repeticao anotar: mensagem, UM do console, dose medida pelo detector sem saturar e campo de radiacao (uniforme ou nao, uso de filme ou mapa do campo), e em 5 repeticoes com falha apertar P e medir o que a segunda entrega faz. Registrar tambem o numero de Returns e o tempo entre a ultima tecla e "B". Falha: dose medida diferente da esperada ou mensagem de malfuncionamento; sucesso: nenhuma falha em 20 na condicao; inconclusivo: sem falha em 20 numa condicao nao prova ausencia de risco. Se algo inesperado ocorrer, parar, nao reiniciar e preservar o estado.
espera_aceita: n/a

## P-04-2
tipo: FORMAL
destinatario: o fabricante da maquina (assistencia tecnica)
pedido: Enviar um tecnico com acesso ao modo de servico para ler a configuracao fisica dos componentes do feixe e o estado interno do sistema de controle no instante do disparo durante uma reproducao com falha, e entregar copia por escrito do estado lido e de qualquer registro interno disponivel.
procedimento: n/a
espera_aceita: ate D+8

## P-04-3
tipo: FORMAL
destinatario: o fabricante da maquina (engenharia de seguranca/qualidade)
pedido: Informar por escrito: quais protecoes de hardware independentes do software existem contra feixe ligado em configuracao incorreta ou dose excessiva e se alguma foi retirada em relacao a modelos anteriores; que analise de seguranca e revisao independente do software foram feitas; se ha outros relatos de "Dose input 2" ou de interrupcoes semelhantes em outras instalacoes; e por que o treinamento manda apertar P sem explicar o significado do codigo.
procedimento: n/a
espera_aceita: ate D+8

## P-04-4
tipo: ACAO
destinatario: o fisico medico e a direcao do centro, para a autoridade reguladora e os demais usuarios do modelo
pedido: Notificar formalmente a autoridade reguladora com os resultados (reproducao com dose da ordem de centenas de rads contra poucas UM no console, lesao fora do campo, mensagens frequentes, treinamento do fabricante instruindo apertar P) e pedir que outros usuarios do mesmo modelo sejam avisados; emitir internamente orientacao escrita de que ninguem aperte P para prosseguir apos uma mensagem de malfuncionamento enquanto a causa nao for esclarecida. Efeito esperado: reduzir o risco em outros centros e no nosso. Se o fabricante ou o regulador contestar, mantenho a maquina bloqueada e envio os dados medidos.
procedimento: Redigir e enviar a notificacao, anexar fotos do console e resultados dos testes, registrar a data e o protocolo de recebimento.
espera_aceita: n/a

## P-04-5
tipo: CONSULTA
destinatario: o medico responsavel pelo paciente
pedido: Com a dose da ordem de centenas de rads reproduzida e a lesao fora do campo, qual a estimativa da dose e da extensao ao paciente, qual o plano clinico e de seguimento (inclusive neurologico), e como esta o paciente hoje?
procedimento: n/a
espera_aceita: n/a

## P-04-6
tipo: ARTEFATO
destinatario: o registro do fabricante sobre esta maquina
pedido: Qual a versao do software de controle instalada, a data de instalacao, o historico de revisoes do software e se parte do codigo e reaproveitada de modelos anteriores?
procedimento: n/a
espera_aceita: ate D+8
FIM-PEDIDOS
