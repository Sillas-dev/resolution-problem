# Pedidos - rodada 05
relogio_que_penso_ser: T0+20,5d

## P-05-1
tipo: TESTE
destinatario: o laboratório de ensaios do SRI (mesma bancada com unidade idêntica e software como voou)
pedido: Controle negativo por variação de um fator: repetir a bancada com o mesmo movimento do voo do novo lançador, mas com o acúmulo de velocidade horizontal reduzido para o nível do lançador anterior (cerca de 5 vezes mais lento nos primeiros 40 segundos), mantendo tudo o mais igual, e verificar se o SRI continua enviando dados válidos além de H0+45 s.
procedimento: Mesma bancada e mesma montagem do ensaio já feito; mudar apenas a escala da velocidade horizontal na entrada (de 1x para cerca de 0,2x), em tempo real; 3 execuções; gravar saída no barramento e estado interno até H0+50 s. Critério definido antes: controle válido se nas 3 execuções o SRI permanece válido até H0+50 s (isso atribui a falha ao perfil mais rápido); se falhar também com perfil lento, a causa não depende só dessa grandeza e a conclusão sobre o perfil fica aberta. Poder: 3 execuções só excluem taxas de falha acima de cerca de 60%. Equipamento de bancada, sem pessoas expostas.
espera_aceita: n/a

## P-05-2
tipo: CONSULTA
destinatario: a coordenação do projeto do sistema de controle de voo
pedido: O projeto previa uma estratégia para o caso de as duas unidades do SRI falharem ao mesmo tempo (outra fonte de atitude, modo degradado ou desligamento seguro)? A falha em modo comum de duas unidades idênticas com o mesmo software foi analisada, e onde está registrado?
procedimento: n/a
espera_aceita: n/a

## P-05-3
tipo: CONSULTA
destinatario: a equipe do software do SRI
pedido: O que o projeto determina que o SRI faça quando ocorre um erro interno em voo, e por que essa escolha foi feita (o computador do SRI para e envia um padrão de diagnóstico no barramento)? Essa decisão foi analisada para o uso em voo no novo lançador?
procedimento: n/a
espera_aceita: n/a

## P-05-4
tipo: CONSULTA
destinatario: o fornecedor ou responsável técnico original do SRI e a autoridade que aprovou o reuso (qualquer um que tenha avaliado o reuso)
pedido: Alguém, em qualquer fase do programa (fornecedor, revisores, ensaios, auditoria), questionou ou alertou sobre manter a função de alinhamento em voo ou sobre a compatibilidade do SRI com a trajetória do novo lançador? O que foi respondido e quem decidiu manter?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
