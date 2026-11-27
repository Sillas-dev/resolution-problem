# Pedidos - rodada 03
relogio_que_penso_ser: T0+2,5d

## P-03-1
tipo: TESTE
destinatario: fisica medica com a operadora e a engenharia clinica, em sala vazia, com o instrumento de medicao independente
pedido: Repetir o mesmo ensaio da rodada anterior (mesma prescricao, mesma sequencia de erro e correcao do modo, mesmo instrumento independente) mudando UM unico fator: o ritmo. A operadora executa os passos de forma deliberadamente lenta, com pausa de cerca de 1 minuto apos corrigir o modo, antes de apertar Return e antes de iniciar o feixe. N=10 tentativas. Registrar em cada uma: mensagem do console, UM indicadas, leitura independente e quantas das 10 falharam. Comparar com o resultado do ensaio em ritmo habitual (parte das tentativas falhou).
procedimento: Sala vazia, operacao do console, instrumento independente posicionado como antes, interromper no primeiro resultado anomalo grave se a leitura saturar o instrumento e reposicionar/limpar antes de seguir. Aprovacao do fisico medico. Poder declarado: com N=10 sem falha so excluo taxa acima de cerca de 30%.
espera_aceita: n/a

## P-03-2
tipo: ACAO
destinatario: medico responsavel pelo tratamento do paciente
pedido: Informar ao medico o resultado da reproducao: em parte das tentativas a leitura independente chegou a cerca de 800 rads e saturou, contra 180 prescritos, e o console indicou poucas UM. Pedir que o medico trate o caso como possivel sobre-exposicao grave localizada na regiao dorsal superior: avaliacao clinica e laboratorial urgente (inclusive pelo quadro de nausea), acompanhamento seriado, consulta com especialista em lesoes por radiacao e decisao sobre internacao. Efeito esperado: conduta clinica compativel com a dose real e nenhum retardo. Se o medico nao tomar conduta, escalo para a direcao do centro.
procedimento: Contato direto hoje do fisico medico com o medico responsavel; registrar conduta e horario.
espera_aceita: n/a

## P-03-3
tipo: CONSULTA
destinatario: os demais operadores do equipamento no servico
pedido: Voces ja corrigiram o campo de modo depois de um erro de digitacao no console e apertaram Return varias vezes ate o cursor voltar a linha de comando? O que aconteceu nessas ocasioes: algum MALFUNCTION, tratamento com dose estranha, paciente que se queixou de dor, queimacao ou choque? Quando, e com quantos pacientes? E o que voces fazem ao aparecer uma mensagem MALFUNCTION: apertam P direto ou avaliam algo antes, e quem os orientou?
procedimento: n/a
espera_aceita: n/a

## P-03-4
tipo: FORMAL
destinatario: fabricante do equipamento (suporte tecnico / seguranca de produto)
pedido: Pedido formal por escrito: informar se ha relatos de outros usuarios do mesmo modelo e da mesma versao de software com eventos semelhantes (dose indicada incoerente com sensacao do paciente, ou falha ligada a correcao do campo de modo no console), e quais comunicados, alertas ou atualizacoes existem para esse tipo de ocorrencia.
procedimento: n/a
espera_aceita: T0+4,5d
FIM-PEDIDOS
