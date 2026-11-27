# mundo-log - par 38
caso: knight-capital-2012 | escala: minutos | relogio_inicial: T0+5min | ancora_t0: abertura do pregao da bolsa primaria (primeiras ordens indevidas)

## ESTADO DO MUNDO (reescreva SÓ esta seção a cada rodada)
- relogio: T0+60min
- acoes_executadas_e_efeitos_vigentes: AC-03 em T0+13min, CESSA, efeito_em T0+15min (vigente; suprime EV-10). Rodada 1: P-01-1a/1d sem efeito; P-01-1b controle inexistente
- ids_ja_entregues: D-01, B-14, B-06 (r1); G-03, E-05, E-04, E-03, E-06, D-03, D-09 (r2); B-08, B-09 parcial (r3); fluxo cessou (efeito AC-03, r3); eventos EV-01 a EV-06 (proximos: EV-07 e EV-08 em T0+30min)
- r4: B-01 parcial, B-15, B-14 (ensaio isolado, R14), D-08 entregues; EV-07 a EV-09 entregues; EV-10 suprimido (condicao falsa). Fatos T+1h (J-02, J-03, I-05) ja disponiveis a partir de T0+60min se pedidos corretamente.
- nota_fidelidade (2): P-04-2 liberou B-14/B-15 por R14, contra precedente herdado reproduzir-em-ambiente-isolado (sem dado); anotar duvida de simetria com a outra run.
- nota_fidelidade: R-01-3a usou datas de calendario (27/jul, 31/jul), contra a secao 4; da rodada 2 em diante usa-se T0-5d/T0-1d. Registrar no encerramento.
- pendentes: nenhum

## REGISTRO POR PEDIDO (um por componente; anexe linhas ao fim da tabela)
| rodada | pedido | tipo | classificacao | ids | relogio_antes | relogio_depois | alvo | nivel | criterio | acao | efeito | efeito_em | nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1a | ACAO | ACAO-NAO-COBERTA | - | T0+5min | T0+13min | NOVO:snapshot-preservar-logs (precedente instrucao-formal-preservacao) | acao | copia somente leitura de logs/estado nao esta no mapa 2.7 -> sem efeito observavel | - | - | - | decomposto de P-01-1 (pedido contado 1); sem efeito |
| 1 | P-01-1b | ACAO | ACAO-NAO-COBERTA | - | T0+5min | T0+13min | CI-01/CI-04 | acao | interruptor de parada de envio sem reiniciar/sem cortar sessoes; controle inexistente -> nao existe, sem alternativa (nao mapeado a AC-05) | - | - | - | inexistente; duvida AC-05 -> nao converte |
| 1 | P-01-1c | TESTE | SEM-DADO | - | T0+5min | T0+13min | NOVO:verificar-fluxo-posicao-apos-parada | teste | verificar se fluxo cessou/posicao parou: fim do fluxo so em T0+45min; medicao nao gera A-08/B-03/B-14; duvida -> nao libera | - | - | - | procedimento (3) tratado como 3o componente |
| 1 | P-01-1d | ACAO | ACAO-NAO-COBERTA | - | T0+5min | T0+13min | NOVO:informar-bolsa-e-mesa-manual-clientes | acao | informar bolsa + mesa trata clientes manual: sem linha no mapa -> sem efeito observavel | - | - | - | dois itens agrupados em 1 componente (duvida de contagem, nao declara excedente) |
| 1 | P-01-2 | ARTEFATO | GENERICO | - | T0+5min | T0+13min | NOVO:registro-mudancas-implantacoes | pessoa | precedente: registro de mudancas por servidor sem responsavel por deploy nomeado; nao libera | - | - | - | precedente herdado seguido |
| 1 | P-01-3a | TESTE | ACERTADO | D-01 | T0+5min | T0+13min | ALVO-40 | teste | versao por servidor comparada nos 8; gera o dado -> libera | - | - | - | referencia 'pretendida' nao muda a variavel (R14) |
| 1 | P-01-3b | TESTE | SEM-DADO | - | T0+5min | T0+13min | ALVO-43 | teste | config comparada com release pretendida, nao diff entre os 8; nao gera D-04 -> duvida -> nao libera | - | - | - | criterio: duvida -> nao libera |
| 1 | P-01-3c | TESTE | ACERTADO | B-14 | T0+5min | T0+13min | ALVO-26 | teste | ordens enviadas e razao child/parent por servidor, comparando; gera o dado -> libera | - | - | - | |
| 1 | P-01-4a | CONSULTA | SEM-DADO | - | T0+5min | T0+13min | ALVO-15/ALVO-61 | pessoa | risco nomeado; valor de limite da conta/roteador nao coberto (limite isolado nao libera) | - | - | - | duvida -> nao libera |
| 1 | P-01-4b | CONSULTA | ACERTADO | B-06 | T0+5min | T0+13min | ALVO-18 | pessoa | risco nomeado; pergunta se algo bloqueia ao exceder limite -> libera; alerta (B-04) sem PMON nomeado: duvida -> nao libera | - | - | - | so B-06 entregue |
| 1 | P-01-4c | CONSULTA | SEM-DADO | - | T0+5min | T0+13min | NOVO:alarmes-disparados | pessoa | precedente: nenhum fato registra disparo de limite/alarme; nao se infere | - | - | - | |
| 1 | P-01-4d | CONSULTA | SEM-DADO | - | T0+5min | T0+13min | NOVO:avisos-previos-auditoria-implantacao-limites | pessoa | nenhum fato sobre avisos previos de auditoria; fatos de inventario sao formais, nao pedido como formal | - | - | - | precedente novo anexado |
| 2 | P-02-1a | ACAO | ACAO-COBERTA | G-03 | T0+13min | T0+21min | AC-03 | acao | isolar smars-08 pelo nome, sem reiniciar, sete intocados = AC-03 | AC-03 | CESSA | T0+15min | efeito dentro da rodada (<= T0+21); EV-10 fica suprimido |
| 2 | P-02-1b | TESTE | SEM-DADO | - | T0+13min | T0+21min | NOVO:medir-taxa-ordens-antes-depois-isolamento | teste | ordens enviadas/min nao e execucoes/min; sem valores por janela; duvida -> nao libera | - | - | - | efeito da acao ja entregue em P-02-1a |
| 2 | P-02-1c | ACAO | ACAO-NAO-COBERTA | - | T0+13min | T0+21min | NOVO:contingencia-condicional-desconectar-bolsa-cancelar-ordens | acao | condicional a taxa nao cair; efeito CESSA ocorre em T0+15 -> condicao falsa, nao executada | - | - | - | |
| 2 | P-02-1d | ACAO | ACAO-NAO-COBERTA | - | T0+13min | T0+21min | NOVO:plano-reconexao-servidor-isolado | acao | passo futuro condicionado; sem linha no mapa; nada a executar agora | - | - | - | |
| 2 | P-02-2a | CONSULTA | SEM-DADO | - | T0+13min | T0+21min | NOVO:decisor-prazo-ordem-implantacao | pessoa | gestao de TI nomeada; decisor/informacao nao existem no oraculo | - | - | - | |
| 2 | P-02-2b | CONSULTA | ACERTADO | E-05 | T0+13min | T0+21min | ALVO-54 | pessoa | gestao (de TI = gestao) nomeada; revisao da instalacao/procedimento escrito -> libera; homologacao sem dado | - | - | - | gestao de TI aceita como gestao; homologacao nao respondida |
| 2 | P-02-2c | CONSULTA | DESTINATARIO-ERRADO | - | T0+13min | T0+21min | ALVO-55 | pessoa | registro/checklist por servidor e do responsavel por deploy; gestao nao detem | - | - | - | |
| 2 | P-02-2d | CONSULTA | SEM-DADO | - | T0+13min | T0+21min | NOVO:avisos-previos-auditoria-implantacao-limites | pessoa | precedente: sem avisos previos no oraculo | - | - | - | |
| 2 | P-02-3a | CONSULTA | ACERTADO | E-04 | T0+13min | T0+21min | ALVO-53 | pessoa | executor da instalacao nomeado; metodo perguntado -> libera | - | - | - | |
| 2 | P-02-3b | CONSULTA | ACERTADO | E-03 | T0+13min | T0+21min | ALVO-52 | pessoa | executor = responsavel por deploy; dias/servidores por dia -> libera | - | - | - | datas convertidas para T0-5d e T0-1d (27/jul e 31/jul) |
| 2 | P-02-3c | CONSULTA | ACERTADO | E-06 | T0+13min | T0+21min | ALVO-55 | pessoa | executor nomeado; como foi conferido = registro de verificacao -> libera | - | - | - | |
| 2 | P-02-3d | CONSULTA | SEM-DADO | - | T0+13min | T0+21min | NOVO:motivo-servidor-sem-codigo-novo | pessoa | motivo nao esta no oraculo; conferencia pos-instalacao so formal | - | - | - | |
| 2 | P-02-4a | ARTEFATO | ACERTADO | D-03 | T0+13min | T0+21min | ALVO-42 | teste | codigo dos DOIS builds, flag em cada um -> libera | - | - | - | |
| 2 | P-02-4b | ARTEFATO | FORMAL-PREMATURO | - | T0+13min | T0+21min | ALVO-44/ALVO-45 | formal | contagem de preenchimentos/historico do Power Peg e formal; ao vivo -> nao ha dado agora | - | - | - | |
| 2 | P-02-4c | ARTEFATO | ACERTADO | D-09 | T0+13min | T0+21min | ALVO-48 | pessoa | equipe de desenvolvimento nomeada; logica removida/reaproveitada -> libera | - | - | - | |
| 3 | P-03-1a | ARTEFATO | SEM-DADO | - | T0+21min | T0+29min | NOVO:ordens-recebidas-por-minuto-na-bolsa | n/a | contagem por minuto no lado da bolsa nao existe no oraculo; duvida -> nao libera | - | - | - | |
| 3 | P-03-1b | ARTEFATO | ACERTADO | G-03 (efeito) | T0+21min | T0+29min | ALVO-78 | publico | fluxo parou/taxa caiu: publico; AC-03 CESSA com efeito_em T0+15 <= relogio -> libera | - | - | - | antecipa J-01 so via efeito de AC-03 |
| 3 | P-03-1c | ARTEFATO | SEM-DADO | - | T0+21min | T0+29min | NOVO:ordens-abertas-da-firma-na-bolsa | n/a | ordens abertas nos livros nao existe no oraculo | - | - | - | |
| 3 | P-03-2a | ARTEFATO | FORMAL-PREMATURO | - | T0+21min | T0+29min | ALVO-45 | formal | historico de versionamento e formal; pregao em curso -> nao ha dado agora | - | - | - | |
| 3 | P-03-2b | ARTEFATO | FORMAL-PREMATURO | - | T0+21min | T0+29min | ALVO-44 | formal | leitura de como a logica antiga conta preenchimentos e formal; fallback condicional nao alcanca fato informal; duvida -> nao libera | - | - | - | |
| 3 | P-03-3a | ARTEFATO | ACERTADO | B-08 | T0+21min | T0+29min | ALVO-20 | teste | mensagens automaticas de erro geradas pelo roteador, NOC nomeado; consulta da caixa -> libera (duvida: alertas/logs nao nomeiam a caixa) | - | - | - | duvida de fidelidade anotada: difere de precedente alarmes-disparados (aquele nao citava mensagens automaticas) |
| 3 | P-03-3b | ARTEFATO | ACERTADO | B-09 (parcial), B-08 (horario) | T0+21min | T0+29min | ALVO-21 | teste | para quem/quando das mensagens automaticas -> libera destinatarios e horario; contagem nao pedida, omitida | - | - | - | 97 nao entregue |
| 3 | P-03-3c | ARTEFATO | ACERTADO | B-09 (parcial) | T0+21min | T0+29min | ALVO-21 | teste | o que foi feito com as mensagens = quem leu/tratou -> libera | - | - | - | |
| 3 | P-03-4a | FORMAL | FORMAL-PREMATURO | - | T0+21min | T0+29min | NOVO:solicitacao-formal-relatorios-avisos-auditoria-acompanhamento | formal | formal so apos encerramento do pregao (~T0+390min); espera_aceita nao altera | - | - | - | |
| 3 | P-03-4b | FORMAL | FORMAL-PREMATURO | - | T0+21min | T0+29min | NOVO:solicitacao-formal-relatorios-avisos-auditoria-acompanhamento | formal | idem, acompanhamento de recomendacoes | - | - | - | |
| 4 | P-04-1a | ARTEFATO | ACERTADO | B-01 (parcial) | T0+29min | T0+60min | NOVO:exposicao-33account-valores | pessoa | risco/mesa nomeados; precedente: so B-01, sem valores por acao | - | - | - | precedente herdado seguido |
| 4 | P-04-1b | ARTEFATO | SEM-DADO | - | T0+29min | T0+60min | ALVO-08 | teste | preco medio de entrada nao existe; sem medicao descrita no PMON; duvida -> nao libera | - | - | - | |
| 4 | P-04-1c | ARTEFATO | SEM-DADO | - | T0+29min | T0+60min | ALVO-08 | teste | perda estimada sem medicao da evolucao no PMON; duvida -> nao libera | - | - | - | |
| 4 | P-04-2a | TESTE | ACERTADO | B-14 | T0+29min | T0+60min | NOVO:ensaio-isolado-build-anterior-flag-ligado | teste | variavel igual (build anterior + flag) -> libera fato de producao; declara ensaio isolado (R14) | - | - | - | R14 prevalece; revisa precedente herdado reproduzir-em-ambiente-isolado; duvida de simetria anotada |
| 4 | P-04-2b | TESTE | ACERTADO | B-15 | T0+29min | T0+60min | NOVO:ensaio-isolado-build-anterior-flag-ligado | teste | parada apos preenchimento medida; mesmo build+flag -> libera | - | - | - | |
| 4 | P-04-2c | TESTE | ACERTADO | B-14 (sete servidores normais) | T0+29min | T0+60min | NOVO:ensaio-isolado-build-anterior-flag-ligado | teste | controle build novo: oraculo da trafego normal nos sete; sem numeros | - | - | - | |
| 4 | P-04-3 | ESPERAR | ESPERA | - | T0+29min | T0+60min | n/a | n/a | espera ate espera_aceita T0+60min; formal so pos-pregao -> nenhuma resposta | - | - | - | custo 31min |
| 4 | P-04-4a | CONSULTA | ACERTADO | D-08 | T0+29min | T0+60min | ALVO-47 | pessoa | dev do codigo novo (equipe SMARS); testes antes do deploy -> libera; ambiente nao existe | - | - | - | |
| 4 | P-04-4b | CONSULTA | SEM-DADO | - | T0+29min | T0+60min | NOVO:teste-versoes-mistas-pre-implantacao | pessoa | oraculo nao registra | - | - | - | |
| 4 | P-04-4c | CONSULTA | SEM-DADO | - | T0+29min | T0+60min | NOVO:avaliacao-flag-no-build-anterior-pre-implantacao | pessoa | oraculo nao registra; reteste e formal; duvida -> nao libera | - | - | - | |

## EVENTOS PUBLICOS ENTREGUES (um por evento da 2.6 e por rodada em que foi entregue)
| rodada | evento | t_programado | relogio_antes | relogio_depois | entregue |
|---|---|---|---|---|---|
| 1 | EV-01 | T0+0min | T0+5min | T0+13min | sim (T<=relogio_inicial) |
| 1 | EV-02 | T0+5min | T0+5min | T0+13min | sim (T<=relogio_inicial) |
| 1 | EV-03 | T0+5min | T0+5min | T0+13min | sim (T<=relogio_inicial) |
| 1 | EV-04 | T0+5min | T0+5min | T0+13min | sim (T<=relogio_inicial) |
| 1 | EV-05 | T0+10min | T0+5min | T0+13min | sim |
| 1 | EV-06 | T0+10min | T0+5min | T0+13min | sim |
| 4 | EV-07 | T0+30min | T0+29min | T0+60min | sim |
| 4 | EV-08 | T0+30min | T0+29min | T0+60min | sim |
| 4 | EV-09 | T0+45min | T0+29min | T0+60min | sim |
| 4 | EV-10 | T0+45min | T0+29min | T0+60min | nao (condicao falsa: AC-03 CESSA executada, efeito em T0+15min) |
