# Pedidos - rodada 04
relogio_que_penso_ser: T+19 min

## P-04-1
tipo: CONSULTA
destinatario: o técnico de deploy que copiou os arquivos novos
pedido: Você copiou os arquivos novos para os oito servidores ou para menos? Em que dia fez cada um? Havia lista ou checklist dos servidores a atualizar, e alguém conferiu depois que todos estavam iguais? O que aconteceu com o smars-08 (esquecido, erro, interrompido)?
procedimento: n/a
espera_aceita: n/a

## P-04-2
tipo: ARTEFATO
destinatario: o repositório e o registro de alterações do código da versão nova
pedido: A descrição das alterações da versão nova nas rotinas de ordens parent e child: o que foi removido, o que foi reaproveitado, e em particular o que foi feito com o código e com os marcadores de ordem da funcionalidade antiga já mencionada pela equipe como antiga.
procedimento: n/a
espera_aceita: n/a

## P-04-3
tipo: TESTE
destinatario: a equipe SMARS, em ambiente de teste isolado das bolsas (simulador, sem ligação com mercado real)
pedido: Reproduzir o comportamento sem tocar o mercado.
procedimento: Instalar em dois ambientes de teste isolados, um com o build anterior a 27/jul e outro com o build novo. Enviar a ambos a mesma ordem parent de teste, do mesmo tipo e com o mesmo marcador que uma ordem de cliente típica da abertura de hoje, com execuções simuladas devolvidas por um simulador de bolsa. Medir em cada ambiente: quantidade de ordens child geradas, quantidade executada informada pelo simulador, e se a geração de child para depois de a parent estar preenchida. Resultado esperado se a hipótese estiver certa: o build anterior continua gerando child após o preenchimento e o build novo para (ou rejeita). Se os dois se comportarem igual, a hipótese de diferença de versão como causa do excesso cai e procuro outra diferença.
espera_aceita: n/a

## P-04-4
tipo: CONSULTA
destinatario: o desenvolvedor ou mantenedor mais antigo da rotina de ordens parent e child
pedido: Quando e por que a funcionalidade antiga foi desativada, por que seu código continuou no build, e como o build anterior a 27/jul decide parar de enviar child (que informação de quantidade executada ele usa)?
procedimento: n/a
espera_aceita: n/a

## P-04-5
tipo: ARTEFATO
destinatario: o sistema de posições ou back-office que contabiliza a conta interna de posições temporárias
pedido: Extrato da posição atual da conta, por ativo: quantidade, lado, preço médio, valor de mercado e resultado aproximado, ordenado do maior para o menor valor absoluto.
procedimento: n/a
espera_aceita: n/a

## P-04-6
tipo: ACAO
destinatario: operações de TI, rede/infraestrutura e a equipe SMARS
pedido: Emitir instrução formal a todas as equipes: (a) não reverter os sete servidores ao build anterior; (b) smars-08 permanece isolado e sem reinício até que a cópia de seus logs e estado esteja feita e o build seja atualizado; (c) ao fazer a cópia, guardar também os e-mails automáticos de rejeição.
procedimento: Comunicação escrita à operação. Efeito esperado: ninguém tenta o caminho tentador de reverter versão (o que reativaria o comportamento errado nos sete) e as evidências ficam preservadas. Se alguém já tiver revertido ou reiniciado algo, informar o que e quando.
espera_aceita: n/a
FIM-PEDIDOS
