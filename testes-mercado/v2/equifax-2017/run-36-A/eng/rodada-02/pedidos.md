# Pedidos - rodada 02
relogio_que_penso_ser: T0+7d

## P-02-1
tipo: ACAO
destinatario: direção de segurança junto com o responsável pelo negócio do site público de contestação (quem pode decidir tirar o portal do ar), executado pela equipe de rede
pedido: Contenção: suspender de forma reversível o acesso público ao portal (página de manutenção), preservando o servidor e seus registros intactos, porque o bloqueio por endereço só reduziu a saída de dados a cerca de 50% e apareceu um segundo endereço. Efeito esperado: cessam as respostas grandes para a internet. Efeito colateral: consumidores ficam sem poder contestar informações (verificar se há prazo legal de atendimento e comunicar). Se, com o portal suspenso, ainda houver saída de dados do servidor ou de outros sistemas, avisem de imediato com origem, destino e volume (indica outro caminho). Critério de retirada: vetor de entrada identificado e corrigido, com verificação por revisão independente, ou decisão da direção. Se a suspensão for negada, bloquear ao menos o segundo endereço e a faixa inteira do provedor dele para o portal.
procedimento: Colocar o portal em modo manutenção a partir do ponto de entrada, sem desligar nem reiniciar o servidor (preserva memória e registros); registrar hora; durante 4 horas medir saída de dados do servidor do portal para a internet e para sistemas internos, contagem de tentativas de novos endereços e chamados de consumidores; reportar os números.
espera_aceita: n/a

## P-02-2
tipo: ARTEFATO
destinatario: aparelho de inspeção de tráfego do data center do portal (via equipe que o mantém), registros de sessões decifradas a partir de T0-30min
pedido: Agora que a inspeção está funcionando, os registros/capturas das sessões decifradas dos dois endereços suspeitos e de qualquer outro endereço de origem externa semelhante: quais requisições foram feitas ao portal (tipo, caminhos, parâmetros, comandos), o que as respostas continham (tipo de dados, campos, quantidade de registros por resposta), o total de bytes enviados, e se há tráfego do servidor do portal para sistemas internos ou para fora na mesma janela.
procedimento: n/a
espera_aceita: n/a

## P-02-3
tipo: ARTEFATO
destinatario: equipe de gestão de vulnerabilidades (quem opera os scanners) e responsável técnico pelo portal
pedido: O resultado da última varredura de vulnerabilidades do portal e do ambiente em que ele roda, com data, os achados classificados por gravidade, e para cada achado grave o status de correção (corrigido, pendente, aceito, em que data); além disso, se existe algum aviso conhecido de falha no software do portal que ainda não tenha sido corrigido.
procedimento: n/a
espera_aceita: n/a

## P-02-4
tipo: ARTEFATO
destinatario: responsável pela gestão de certificados e dono do projeto de atualização de certificados do aparelho de inspeção (outra função que não a equipe consultada na rodada anterior)
pedido: O inventário de certificados do aparelho de inspeção com a data de vencimento de cada um (principalmente os 67 repostos), a data em que o primeiro venceu, se havia alerta ou controle de validade e quem era o dono, e o registro do projeto de atualização (quando foi aprovado, por que não concluiu antes).
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
