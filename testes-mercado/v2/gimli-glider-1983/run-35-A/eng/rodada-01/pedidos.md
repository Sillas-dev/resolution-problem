# Pedidos - rodada 01
relogio_que_penso_ser: T0+0d

## P-01-1
tipo: ACAO
destinatario: diretoria da companhia e controle operacional (quem decide o despacho das aeronaves)
pedido: Suspender o despacho das demais aeronaves do mesmo modelo da frota da companhia, enquanto a causa do evento nao for identificada. Aeronaves que ja estiverem em voo concluem o trecho e ficam retidas no destino. Efeito esperado: nenhuma outra aeronave do modelo opera sob a possivel causa comum. Se a medida piorar algo (por exemplo, aeronaves retidas em local sem condicao de guarda ou de inspecao), voltar a liberar apenas as que tiverem a verificacao independente que a investigacao definir. Criterio de retirada: causa identificada com evidencia e barreira independente verificada na frota.
procedimento: Comunicar a decisao ao controle operacional, listar quantas aeronaves do modelo a companhia opera, onde estao e quando cada uma voa a seguir, e informar quem mais (fabricante, autoridade, outros operadores) precisa ser avisado.
espera_aceita: n/a

## P-01-2
tipo: ACAO
destinatario: equipe de investigacao e equipe de manutencao responsavel pela aeronave do evento
pedido: Isolar a aeronave do evento sem nenhuma intervencao, e preservar com cadeia de custodia os gravadores de bordo, as copias integras dos registros de manutencao e de preparo do voo, e amostras de qualquer fluido ou insumo de bordo e da fonte que abasteceu a aeronave, antes de qualquer descarte ou reutilizacao. Efeito esperado: evidencia nao se perde. Se a preservacao exigir mover ou abrir algo que possa alterar o estado da aeronave, parar e registrar antes.
procedimento: Lacrar acesso a aeronave; copiar os dados dos gravadores sem alterar o original; recolher e identificar as amostras; guardar copias dos registros; informar o que foi preservado, onde e com quem.
espera_aceita: n/a

## P-01-3
tipo: ARTEFATO
destinatario: os dados dos gravadores de bordo da aeronave do evento (equipe de investigacao que os le)
pedido: A sequencia temporal dos parametros registrados desde antes dos primeiros alarmes ate o pouso: estado e desempenho dos dois motores, estado dos sistemas eletricos e de instrumentos, alarmes (qual, quando, em que ordem) e quaisquer quantidades registradas a bordo. Indicar o que mudou primeiro e o que mudou depois, com horario.
procedimento: n/a
espera_aceita: n/a

## P-01-4
tipo: ARTEFATO
destinatario: o registro de preparo do voo do evento (equipe de operacoes e despacho que o preparou)
pedido: O registro completo de preparo do voo do evento: o que foi calculado como necessario, o que foi carregado e por quem, os valores e as unidades usados, as verificacoes feitas antes da partida e quem as assinou, e como esses valores se comparam com os dos voos anteriores da mesma aeronave.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
