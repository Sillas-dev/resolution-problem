# Pedidos - rodada 02
relogio_que_penso_ser: T0+3d

## P-02-1
tipo: TESTE
destinatario: a equipe independente (sob supervisão da comissão) que examina os equipamentos recolhidos dos destroços, em conjunto com quem fabrica o SRI
pedido: Peço a leitura não destrutiva, sob cadeia de custódia, das unidades de referência inercial (SRI) recolhidas, principal e reserva se ambas existirem: o que cada unidade gravou ou transmitiu nos instantes antes de H0+36 s, incluindo mensagens de diagnóstico, estado de cada unidade e qualquer dado de saída que possa ter sido interpretado pelo computador de bordo como dado de voo. Se só uma unidade foi recolhida, dizer qual.
procedimento: Primeiro registrar a identificação e o estado físico de cada unidade recolhida, copiar a memória/registros sem alterar o original (exame destrutivo só depois, com aprovação da comissão), e comparar o conteúdo lido com a cronologia da telemetria recebida em solo. Critério: se o dado lido mostra saída anômala antes do desvio, H1 ganha; se mostra saída nominal e bocais divergentes do comando, H2 volta a ser viável.
espera_aceita: n/a

## P-02-2
tipo: ARTEFATO
destinatario: a equipe de telemetria que produziu os gráficos parâmetro x tempo
pedido: Peço, nos gráficos já processados entre H0+30 s e H0+42 s, o comando de deflexão enviado a cada bocal e a posição medida do mesmo bocal, juntos no mesmo eixo de tempo, e a atitude medida do veículo (a que o sistema de bordo usou) comparada com a atitude real obtida pelo radar. Dizer se a posição segue o comando e se o comando precede o desvio de atitude medido.
procedimento: n/a
espera_aceita: n/a

## P-02-3
tipo: FORMAL
destinatario: a gestão do programa e o responsável técnico pela especificação e qualificação do SRI e do software herdado, por solicitação formal da comissão
pedido: Solicitação formal da comissão: (a) a especificação e as premissas de projeto do SRI e do software herdados do lançador anterior, incluindo as faixas de valores e condições de voo para as quais foram validados; (b) o registro de decisão que aprovou o reaproveitamento para este veículo, quem decidiu e com que informação; (c) a análise de que a trajetória e as condições do novo veículo cabem nessas premissas; (d) o dossiê de qualificação e as revisões de projeto aplicáveis; (e) relatórios e avisos prévios de auditoria e qualidade, e o acompanhamento de recomendações anteriores.
procedimento: n/a
espera_aceita: T0+10d

## P-02-4
tipo: ARTEFATO
destinatario: a equipe de integração e ensaios do programa
pedido: Peço o registro dos ensaios de integração realizados antes do voo para o sistema de navegação e controle: se houve ensaio ponta a ponta com o SRI real (não simulado) alimentando o computador de bordo e os atuadores, com a trajetória prevista deste veículo (e não a do lançador anterior), ou se o SRI foi simulado nos ensaios; datas, o que foi coberto e o que ficou de fora e por quê.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
