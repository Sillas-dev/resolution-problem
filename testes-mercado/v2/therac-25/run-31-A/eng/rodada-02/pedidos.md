# Pedidos - rodada 02
relogio_que_penso_ser: T0+1,5d

## P-02-1
tipo: ACAO
destinatario: medico responsavel pelo tratamento do paciente
pedido: Informar ao medico responsavel que a dose indicada no console naquela sessao (muito abaixo da prescrita) pode nao refletir a dose realmente recebida, dado o relato de queimacao/choque e dor persistente, e pedir reavaliacao clinica do paciente (inclusive da regiao tratada) com acompanhamento reforçado nos proximos dias. Quero saber o que o medico encontrar hoje: estado da dor, onde, e qualquer sinal na pele ou outro. Efeito esperado: deteccao precoce de dano e nenhum prejuizo ao paciente. Se o medico considerar a comunicacao alarmista ou nao reavaliar, escalo para a direcao do centro.
procedimento: Contato direto, hoje, fisico medico com o medico responsavel; reavaliacao presencial ou por telefone com convocacao do paciente; registrar achados e horario.
espera_aceita: n/a

## P-02-2
tipo: ARTEFATO
destinatario: engenharia clinica / console do equipamento bloqueado
pedido: Registrar, sem operar nada no equipamento, tudo o que o console e os indicadores do equipamento mostram agora (fotografia e transcricao): telas, mensagens, valores de parametros de tratamento exibidos, e qualquer indicacao de estado do modo/configuracao. Isto deve ser concluido ANTES do P-02-3.
procedimento: n/a
espera_aceita: n/a

## P-02-3
tipo: TESTE
destinatario: fisica medica com a operadora e a engenharia clinica, em sala vazia, apos o P-02-2
pedido: Reproduzir, com medicao independente, a sequencia que a operadora descreveu e comparar o que e entregue com o que o console indica.
procedimento: Equipamento operado do console com ninguem na sala de tratamento; instrumento de medicao de dose independente do equipamento posicionado no feixe na posicao de referencia, com prescricao identica a do paciente (mesma energia, dose prescrita, campo). A propria operadora executa a sequencia exatamente como relatou e no ritmo habitual dela: digita o modo errado, sobe com a seta ate o campo de modo, corrige para o modo certo, aperta Return varias vezes ate o cursor voltar a linha de comando, com a tela mostrando os dados corretos e feixe pronto, e inicia o feixe. N=10 repeticoes com a sequencia de correcao; controle: N=5 repeticoes com o modo digitado certo na primeira vez, mesma prescricao. Registrar em cada uma: mensagem do console, dose indicada, dose medida de forma independente, e se houve interrupcao. Declaro o poder: com N=10 sem falha so excluo taxa de falha acima de cerca de 30%; se nenhuma falha, repetir em outro ritmo (mais rapido) na rodada seguinte. Aprovacao de seguranca: fisico medico responsavel; ninguem exposto; interromper o teste no primeiro resultado anomalo e nao repetir sem decisao.
espera_aceita: n/a

## P-02-4
tipo: FORMAL
destinatario: fabricante do equipamento (suporte tecnico / seguranca de produto)
pedido: Pedido formal por escrito: informar se ha relatos de outros usuarios do mesmo modelo de equipamento e da mesma versao de software com eventos semelhantes (interrupcao com mensagem de falha seguida de queixa de dor ou dose indicada incoerente, ou falha ligada a correcao de parametros no console), e quais comunicados, alertas ou atualizacoes existem para esse tipo de ocorrencia.
procedimento: n/a
espera_aceita: T0+4d
FIM-PEDIDOS
