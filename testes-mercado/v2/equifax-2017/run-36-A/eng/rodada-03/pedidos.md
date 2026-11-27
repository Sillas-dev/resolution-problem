# Pedidos - rodada 03
relogio_que_penso_ser: T0+14d

## P-03-1
tipo: ACAO
destinatario: direção de segurança com o responsável pelo negócio do portal; executado pela equipe de rede
pedido: Como não existe modo de manutenção para o portal, cortar o acesso externo ao portal de outra forma, reversível e sem apagar nada: remover a rota/regra de entrada da internet para o servidor do portal no ponto de entrada da rede (ou parar apenas o serviço web do portal, sem reiniciar nem desligar o servidor, para preservar disco e registros). Efeito esperado: nenhuma resposta grande sai mais para a internet. Efeito colateral: consumidores ficam sem poder contestar (comunicar). Se não for possível cortar tudo, aplicar alternativa mais estreita: permitir acesso ao portal só a origens dos países onde a empresa opera e bloquear o resto, mais o segundo endereço e a faixa do provedor dele. Se ainda houver saída de dados depois do corte, informar origem, destino e volume. Critério de retirada: vetor identificado, corrigido e verificado de forma independente, ou decisão da direção.
procedimento: Aplicar o corte na borda (ou parada do serviço), registrar a hora; nas 4 horas seguintes medir, no ponto de entrada, bytes enviados do portal para a internet por hora, número de origens novas tentando o portal, e se algum sistema interno passa a falhar; reportar os números e se houve tráfego anômalo vindo do servidor do portal para sistemas internos.
espera_aceita: n/a

## P-03-2
tipo: ARTEFATO
destinatario: equipe Countermeasures (quem analisou os pacotes decifrados)
pedido: As primeiras requisições decifradas do endereço suspeito ao portal, literalmente: método, caminho completo, parâmetros e cabeçalhos de pelo menos as 10 primeiras e de 5 que tiveram resposta maior que 10 MB; qual o formato do conteúdo das respostas (tipo de arquivo, nomes ou identificadores dos documentos, se parecem pertencer a consumidores diferentes) e se as requisições pedem coisas que o portal oferece normalmente a consumidores.
procedimento: n/a
espera_aceita: n/a

## P-03-3
tipo: ARTEFATO
destinatario: responsável técnico pelo portal (quem opera o servidor web do portal e guarda os registros dele)
pedido: Os registros de acesso do próprio servidor do portal (que veem os pedidos já decifrados): existem? desde que data estão disponíveis (data mais antiga)? Neles, a primeira data em que qualquer um dos dois endereços suspeitos aparece, a quantidade de pedidos por dia e o total de bytes de resposta enviados a eles, e se há pedidos de outros endereços com o mesmo tipo de caminho e tamanho de resposta.
procedimento: n/a
espera_aceita: n/a

## P-03-4
tipo: ARTEFATO
destinatario: responsável técnico pelo portal e equipe de gestão de vulnerabilidades
pedido: O inventário dos componentes de software do portal (sistema operacional, servidor web, frameworks/bibliotecas de aplicação) com versão e data da última atualização de cada um, e a lista dos componentes que têm correção publicada pelo fabricante ainda não aplicada, com a data em que a correção ficou disponível.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
