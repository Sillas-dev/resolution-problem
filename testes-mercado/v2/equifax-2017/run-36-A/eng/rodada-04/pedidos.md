# Pedidos - rodada 04
relogio_que_penso_ser: T0+19d

## P-04-1
tipo: ACAO
destinatario: desenvolvedores das aplicações e gestão de vulnerabilidades, com a equipe de rede
pedido: Contenção do risco latente: o portal tem o framework de aplicação defasado e não existe inventário completo; localizar, em todas as aplicações da empresa voltadas à internet (e nas que ficam atrás delas), o mesmo framework em versão anterior a 2.3.32 / 2.5.10.1 (olhar nos pacotes e nos servidores, não em listas). Para cada uma encontrada, restringir o acesso externo de forma reversível até a correção ser aplicada e testada, e me dizer quantas e quais funções atendem. Efeito esperado: nenhuma outra aplicação exposta com o mesmo componente. Se restringir derrubar função crítica de negócio, avisar a direção antes de aplicar e usar a alternativa de limitar a origens necessárias.
procedimento: Buscar o framework e sua versão nos pacotes e arquivos de cada aplicação voltada à internet e nos servidores que as hospedam; listar aplicação, responsável, versão, exposta à internet sim/não, e o que foi feito; reportar a contagem.
espera_aceita: n/a

## P-04-2
tipo: TESTE
destinatario: equipe de segurança, em ambiente de teste isolado (sem dados reais e sem acesso à internet), com aprovação de quem responde pela segurança
pedido: Validar a causa: numa cópia isolada do portal com exatamente a mesma versão do framework de produção, verificar se ela é suscetível à falha que as versões 2.3.32 / 2.5.10.1 corrigiram (controle positivo), e fazer a mesma verificação, com a mesma configuração, numa cópia com a versão corrigida (controle negativo). Também verificar se a cópia suscetível entregaria documentos ou arquivos do servidor a um cliente externo.
procedimento: Montar duas cópias idênticas do portal em rede isolada, diferindo só na versão do framework; aplicar à vulnerável e à corrigida o mesmo conjunto de verificações de suscetibilidade, com uma ação inofensiva de marcação; registrar resultado de cada uma. Critério de sucesso (definido antes): a vulnerável responde à marcação e a corrigida não. Falha: a vulnerável não responde (então H1 enfraquece e o vetor é outro). Inconclusivo: configuração da cópia diferente da produção (repetir com cópia fiel). N: 3 repetições por cópia.
espera_aceita: n/a

## P-04-3
tipo: FORMAL
destinatario: direção de segurança, para acionar perícia forense externa independente (apoio externo) com acesso ao material do incidente
pedido: Solicitação formal de perícia externa que (a) analise os arquivos das capturas decifradas já existentes e entregue literalmente as primeiras requisições de cada endereço suspeito (método, caminho, parâmetros, cabeçalhos) e quantos documentos e consumidores distintos aparecem nas respostas, e (b) examine a cópia do disco do servidor do portal (preservada, sem reiniciar) em busca de arquivos ou contas deixados pelo atacante, conexões feitas para sistemas internos e credenciais que o portal usava. Informar a data mais antiga com vestígio do atacante.
procedimento: n/a
espera_aceita: T0+26d

## P-04-4
tipo: CONSULTA
destinatario: gestão de vulnerabilidades e a função responsável por aplicar correções no portal (quem decide prazos de correção)
pedido: Sobre a falha de segurança do framework do portal: quando a empresa recebeu o aviso, por qual canal, a quem foi distribuído, qual prazo de correção foi dado e quem respondia por aplicar no portal; por que o portal não foi corrigido; e se o endereço do portal estava entre os 958 endereços da varredura de T0-136d e se a assinatura foi testada contra um alvo sabidamente vulnerável antes de ser dada como negativa.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
