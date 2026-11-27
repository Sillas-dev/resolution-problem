# Pedidos - rodada 05
relogio_que_penso_ser: T0+32d

## P-05-1
tipo: TESTE
destinatario: equipe de integracao e ensaios do sistema de bordo, em banca de integracao com o computador de bordo e seu software de voo (sem veiculo e sem pessoas expostas)
pedido: Em banca, injetar a falha observada: no instante equivalente a 36,7 s apos a decolagem simulada, o equipamento de referencia inercial reserva deixa de enviar dados validos e cerca de 0,05 s depois o ativo envia o padrao de diagnostico no lugar do dado de atitude. Observar e informar o que o computador de bordo comanda aos bocais, se usa o padrao como dado de atitude, e se ha algum modo degradado ou outra fonte de atitude.
procedimento: Banca isolada, com o mesmo software de voo do voo perdido e a sequencia real de voo simulada; caso positivo: injetar a falha como descrita e gravar atitude vista pelo computador, comandos de bocal e o instante em que atingem deflexao extrema; controle negativo: mesma sequencia sem injecao (nenhuma deflexao extrema). Repetir cada caso no minimo 3 vezes. Criterios antes: sucesso = o caso com falha reproduz deflexao extrema como na telemetria e o controle nao; falha = comando coerente com ultima atitude valida (a causa da guinada seria outra); inconclusivo = banca sem a mesma versao do software. Se a banca nao existir, informar.
espera_aceita: n/a

## P-05-2
tipo: ARTEFATO
destinatario: equipe de integracao e ensaios do programa (relatorios de ensaio e de simulacao)
pedido: Os relatorios das simulacoes e dos ensaios de voo completo do sistema de bordo feitos antes do voo, dizendo se usaram o equipamento de referencia inercial real ou um modelo dele, se usaram a trajetoria do novo veiculo e a sequencia de contagem real, e o que cada um concluiu.
procedimento: n/a
espera_aceita: n/a

## P-05-3
tipo: CONSULTA
destinatario: gestao do programa e fornecedor do equipamento de referencia inercial
pedido: Que outros veiculos, missoes ou programas, em desenvolvimento ou em operacao, usam o mesmo equipamento ou o mesmo software, e se os responsaveis por eles ja foram informados do que se encontrou.
procedimento: n/a
espera_aceita: n/a

## P-05-4
tipo: TESTE
destinatario: fornecedor do equipamento de referencia inercial, em banca de ensaio com equipamento igual ao de voo
pedido: Validar uma correcao candidata em bancada: repetir o ensaio com a trajetoria do novo veiculo, mas com a funcao de alinhamento encerrada no momento da decolagem (e, em outra rodada, com a conversao protegida contra valor fora da faixa), e verificar se desaparece a excecao e se a navegacao continua correta pelo resto do voo simulado.
procedimento: Banca isolada; mesma sequencia de contagem e de voo; casos: (a) software original (reproduz a falha, controle positivo ja obtido); (b) alinhamento encerrado na decolagem; (c) conversao protegida; (d) ambos. Medir: ocorrencia de excecao, valor de BH, erro de atitude ao longo de todo o voo simulado, nenhum efeito sobre reinicio de contagem. Criterios antes: sucesso = sem excecao e erro de atitude dentro do requisito; falha = excecao persistir ou erro de atitude fora do requisito; inconclusivo = dados do novo veiculo incompletos. Repetir no minimo 3 vezes cada caso. Isto nao aprova a correcao: so mostra se ela remove a causa; qualificacao e revisao independente continuam necessarias.
espera_aceita: n/a
FIM-PEDIDOS
