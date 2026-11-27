# Pedidos - rodada 01
relogio_que_penso_ser: T0+0d

## P-01-1
tipo: ACAO
destinatario: direção do programa e operador responsável pela autorização dos lançamentos
pedido: Suspender a autorização e a integração de qualquer novo voo do mesmo veículo e configuração até a comissão concluir a análise. Efeito esperado: nenhum novo voo com a mesma configuração enquanto a causa é desconhecida, sem alterar nada nos dados, nos equipamentos recolhidos e nas versões de software e configuração existentes. Se houver contrato ou segurança de área que exija outra coisa, informar a restrição.
procedimento: Emitir a ordem de suspensão e de congelamento (preservar sem modificar) dos dados brutos, do hardware recolhido e dos registros de configuração. Se a suspensão se mostrar inviável, a alternativa é só exigir aprovação da comissão antes de qualquer novo voo.
espera_aceita: n/a

## P-01-2
tipo: ARTEFATO
destinatario: equipe de análise de telemetria e trajetória que apoia a comissão
pedido: A cronologia do voo reconstruída a partir da telemetria e do radar, do instante da ignição até a autodestruição, com o instante e o sistema do primeiro parâmetro fora do esperado e a ordem em que os demais sistemas passaram a se desviar.
procedimento: n/a
espera_aceita: n/a

## P-01-3
tipo: ARTEFATO
destinatario: engenharia de navegação e controle do veículo (equipe que mantém esses sistemas)
pedido: Os dados registrados pelos sistemas de navegação e de controle de atitude nos segundos anteriores ao desvio e durante ele (medições dos sensores, estado e mensagens do computador de bordo, comandos enviados aos atuadores) e a avaliação da equipe sobre se esses dados são coerentes com o que o radar observou.
procedimento: n/a
espera_aceita: n/a

## P-01-4
tipo: ARTEFATO
destinatario: engenharia de projeto do programa
pedido: A lista de diferenças entre este veículo e a família anterior: o que foi reaproveitado (hardware, software, parâmetros, métodos de análise e de ensaio), o que mudou, e as condições de voo em que o reaproveitado foi validado, comparadas às condições previstas neste voo.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
