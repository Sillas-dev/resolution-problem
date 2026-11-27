# Pedidos - rodada 06
relogio_que_penso_ser: T+35 min

## P-06-1
tipo: CONSULTA
destinatario: gestão de risco e conformidade da firma
pedido: Que controles automáticos existem antes de uma ordem sair do roteador para a bolsa (limite de quantidade ou valor por ordem, por ativo, por minuto, ou agregado da firma)? Algum deles bloqueia sozinho ou todos só informam? E o limite da conta interna de posições temporárias: quem foi avisado ao ultrapassá-lo, e o que a política manda fazer?
procedimento: n/a
espera_aceita: n/a

## P-06-2
tipo: ARTEFATO
destinatario: o registro do processo de teste e de aprovação da versão nova antes de ir para produção
pedido: Quais testes foram feitos na versão nova antes da implantação (incluindo testes com ordens do programa da bolsa e testes de regressão com a funcionalidade antiga), quem aprovou e se havia plano de reversão e checagem pós-implantação.
procedimento: n/a
espera_aceita: n/a

## P-06-3
tipo: ARTEFATO
destinatario: a documentação e as revisões de código do roteador
pedido: Há registro de revisão ou decisão sobre remover o código da funcionalidade antiga quando ela foi desativada, e sobre a reutilização do mesmo marcador pelo programa novo da bolsa?
procedimento: n/a
espera_aceita: n/a

## P-06-4
tipo: ARTEFATO
destinatario: o monitor de tráfego do roteador e a mesa de operações
pedido: Estado atual: volume enviado às bolsas pelos sete servidores, razão child por parent, e andamento da liquidação (percentual das posições zeradas, resultado aproximado até agora).
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
