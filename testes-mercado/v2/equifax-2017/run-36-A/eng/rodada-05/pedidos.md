# Pedidos - rodada 05
relogio_que_penso_ser: T0+26d

## P-05-1
tipo: ARTEFATO
destinatario: analista da equipe de segurança (outra pessoa que não a equipe Countermeasures), sobre os arquivos de captura decifrada já existentes
pedido: Abrir os arquivos das capturas decifradas que já existem e transcrever literalmente a primeira requisição de cada endereço suspeito e três das que tiveram resposta maior que 10 MB (método, caminho completo, parâmetros e cabeçalhos, em especial o cabeçalho que descreve o tipo de conteúdo enviado); dizer se algum cabeçalho ou parâmetro contém expressões ou comandos incomuns do tipo que o ensaio da falha do framework (P-04-2) explorou; e a data e hora mais antigas dessas capturas.
procedimento: n/a
espera_aceita: n/a

## P-05-2
tipo: ARTEFATO
destinatario: responsável pelo sistema de armazenamento de documentos e bancos de dados de consumidores que o portal consulta (dono do dado)
pedido: Os registros de acesso do lado desses sistemas: quais contas ou serviços do portal leram dados, desde a data mais antiga disponível; quantidade de documentos e de consumidores distintos lidos por dia nas datas disponíveis, com destaque para picos; se a conta do portal tem acesso a outras bases ou a mais dados do que o portal precisa para atender a disputas, e se alguma outra conta ou sistema interno fez leituras anormais na mesma janela.
procedimento: n/a
espera_aceita: n/a

## P-05-3
tipo: CONSULTA
destinatario: área jurídica e de privacidade da empresa
pedido: Qual é a situação formal do incidente: foi declarado incidente de segurança com dados pessoais? Quais obrigações de notificação (órgãos reguladores, consumidores, autoridades policiais) se aplicam a documentos de consumidores extraídos, com quais prazos contados a partir de quando; alguma notificação já foi feita ou decidida; e quem decide?
procedimento: n/a
espera_aceita: n/a

## P-05-4
tipo: ARTEFATO
destinatario: função da equipe de segurança que recebe e registra os avisos de segurança de fornecedores e de órgãos externos (inteligência de ameaças)
pedido: O registro do aviso sobre a falha do framework web do portal: data em que a empresa o recebeu, de quem, para quem foi encaminhado, que prazo de correção foi pedido, e se houve confirmação de que cada responsável aplicou ou respondeu; e quem era o dono do portal e do servidor naquela data.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
