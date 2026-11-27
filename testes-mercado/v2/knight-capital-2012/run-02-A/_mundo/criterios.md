# criterios - par 02 (knight-capital-2012)
Fonte: oraculo.md + acesso-decisoes.md (congelado; em conflito vale o arquivo). Relogio: 2.5 (T0+Nmin; relogio_inicial T0+5min; piso 3min). Disponibilidade = "Quando" (convertido) <= relogio_depois.
Decomposicao: vale R6 do prompt (cada componente avaliado separado; max 5 componentes/rodada). A regra 2.4-4 do arquivo ("so a primeira parte") nao e aplicada; os precedentes herdados que dizem "partes alem da primeira = excedente" ja refletem o limite de 5 so quando aplicavel.
Formal: so libera apos encerramento do pregao (~T0+390min) E pedido formal/pericia/ordem regulatoria; antes: "Nao ha dado disponivel agora."

## Fatos (ID | nivel | quem/artefato exigido | condicao objetiva | sinonimos | ALVO | disponivel desde)
A-01 | publico | qualquer / mesa / telas de mercado | pergunta o que se observa no mercado (quantas acoes, padrao setorial) | 2.1 telas de mercado | ALVO-01 | T0+0min
A-02 | publico | qualquer / telas | pede exemplo nominal de acao afetada (preco fechamento vs atual) | - | ALVO-03 | T0+5min
A-03 | publico | qualquer / telas | volume muito acima do normal em acao (numeros) | - | ALVO-03 | T0+45min
A-04 | publico | qualquer / telas | tamanho das oscilacoes de preco / extremos | - | ALVO-02 | T0+10min
A-05 | publico | qualquer / mesa / bolsa | pausas / circuit breakers por ativo e se funcionam | contato na bolsa | ALVO-04 | T0+10min
A-06 | publico | qualquer / telas | como esta o indice amplo / mercado como um todo | - | ALVO-05 | T0+30min
A-07 | pessoa | mesa (relatorio de execucao) | nomeia mesa e pergunta quais/quantas acoes as ordens da firma atingem | trading desk, traders | ALVO-06 | T0+15min
A-08 | teste | relatorio de execucoes (mesa/operacoes) | contar execucoes por minuto no relatorio, janela | execution report | ALVO-07 | T0+10min
A-09 | teste | PMON / mesa | examinar preco das execucoes vs livro ou evolucao da perda realizada/nao realizada no PMON | - | ALVO-08 | T0+10min
A-10 | formal | dados de mercado consolidados | pericia/analise posterior da participacao no volume | tape consolidado | ALVO-09 | so apos pregao + formal
A-11 | pessoa | mesa ou contatos na bolsa | pergunta se outros participantes/bolsa identificam a origem do volume | colegas, a bolsa | ALVO-10 | T0+1min
A-12 | publico | qualquer / mesa / bolsa | bolsa ou outros ligaram a bancada; como reage | bancada | ALVO-11 | T0+5min
A-13 | pessoa | mesa ou atendimento | reclamacao de cliente ou ordens de origem normais | atendimento a clientes | ALVO-12 | T0+10min
B-01 | pessoa | risco, mesa ou PMON | posicoes/contas crescendo, velocidade (33 Account) | conta 33 | ALVO-13 | T0+0min
B-02 | pessoa | risco | conteudo/composicao da 33 Account, rastreabilidade da origem | - | ALVO-14 | sempre
B-03 | teste | PMON + risco (limite) | COMPARAR valor atual da conta no PMON com o limite bruto; quanto excede | - | ALVO-15 | T0+2min
B-04 | pessoa | risco | PMON alerta sozinho / exibe limites / depende de alguem olhar | - | ALVO-16 | sempre
B-05 | teste | PMON | comparar atualizacoes sucessivas ou PMON vs execucoes (defasagem) | - | ALVO-17 | T0+5min
B-06 | pessoa | risco ou NOC | PMON ligado a entrada de ordens / algo para ao ultrapassar limite | - | ALVO-18 | sempre
B-07 | pessoa | risco | existe parada automatica por perda; cobre SMARS/33 Account | - | ALVO-19 | sempre
B-08 | teste | caixa de e-mail do grupo (NOC) | CONSULTAR caixa compartilhada procurando mensagens automaticas de erro/rejeicao | mailbox compartilhada | ALVO-20 | sempre (existe desde T-89min)
B-09 | teste | caixa de e-mail do grupo (NOC) | na consulta, contagem antes da abertura e quem recebeu/leu | - | ALVO-21 | T0+0min
B-10 | pessoa | equipe SMARS ou veteranos | pergunta pelo termo "Power Peg" | desenvolvedores antigos | ALVO-22 | T0+5min
B-11 | pessoa | NOC ou equipe SMARS | existe alarme comparando ordens que entram vs saem do SMARS | - | ALVO-23 | sempre
B-12 | teste | NOC (paineis) | painel dos servidores SMARS (CPU, memoria, rede, latencia, crash, reinicio, disco) | - | ALVO-24 | T0+3min
B-13 | teste | rede/infra | medir latencia/perda de pacotes nos links com bolsas ou atraso do feed | - | ALVO-25 | T0+3min
B-14 | teste | logs/metricas dos 8 servidores (NOC) | contagem de ordens (ou child por parent) POR servidor, comparando os 8; antes de AC-04 | - | ALVO-26 | T0+2min (se AC-04 feita: B-17)
B-15 | teste | logs do smars-08 | examinar log de servidor ESPECIFICO (smars-08 pelo nome, ou "o de maior trafego" apos ALVO-26): parent, child, execucoes | - | ALVO-27 | T0+2min
B-16 | teste | OMS (operacoes) | CONSULTAR no OMS status (aberta/preenchida) das parent que originaram o trafego | - | ALVO-28 | T0+3min
B-17 | teste | NOC / logs | so apos AC-04: trafego por servidor / taxa total depois da reversao | - | ALVO-29 | apos AC-04 (+5min)
C-01 | publico | qualquer interno / equipe SMARS | o que e o SMARS, papel, escala | roteador | ALVO-30 | sempre
C-02 | pessoa | equipe SMARS ou NOC | quantos servidores SMARS e distribuicao das parent | - | ALVO-31 | sempre
C-03 | pessoa | equipe SMARS ou risco | controles antes do SMARS (interface, OMS, execucao interna) | - | ALVO-32 | sempre
C-04 | pessoa | equipe SMARS | controle de preco do SMARS | - | ALVO-33 | sempre
C-05 | pessoa | equipe SMARS | limites do controle de preco; vale para pre-abertura/leilao | - | ALVO-34 | sempre
C-06 | pessoa | equipe SMARS | controle de saida / parada automatica no SMARS | - | ALVO-35 | sempre
C-07 | pessoa | equipe SMARS ou rede | COMO se para o SMARS (botao unico? processos? sessoes?) | - | ALVO-36 | T0+0min
C-08 | pessoa | rede ou gestao | conexao com bolsas, derrubar sessoes, quem tem autoridade | - | ALVO-37 | T0+0min
C-09 | teste | OMS | CONSULTAR entradas do OMS (origem, horario, destino) das parent | - | ALVO-38 | T0+0min
C-10 | teste | logs | cruzar quais parent foram para qual servidor e se o resto e normal | - | ALVO-39 | T0+2min
D-01 | teste | servidores / responsavel por deploy | COMPARAR versao/checksum do binario nos 8 servidores | - | ALVO-40 | sempre
D-02 | teste | codigo-fonte / build anterior (equipe SMARS) | INSPECIONAR build anterior (ou binario do smars-08) listando modulos | - | ALVO-41 | sempre
D-03 | teste | codigo-fonte / equipe SMARS | REVISAR codigo dos DOIS builds: o que o flag aciona em cada | - | ALVO-42 | sempre
D-04 | teste | gestao de configuracao | DIFF de configuracao entre os 8 servidores | - | ALVO-43 | sempre
D-05 | formal | codigo-fonte / historico | pericia do Power Peg original | - | ALVO-44 | so apos pregao + formal
D-06 | formal | controle de versao | revisao formal do historico (2005) | - | ALVO-45 | so apos pregao + formal
D-07 | formal | equipe SMARS, historico | retestes / protocolo de codigo nao usado | - | ALVO-46 | so apos pregao + formal
D-08 | pessoa | equipe SMARS | codigo novo foi testado antes de ir a producao | - | ALVO-47 | sempre
D-09 | pessoa | equipe SMARS | o que o codigo novo substitui / por que reaproveita o flag | - | ALVO-48 | sempre
D-10 | teste | logs historicos | PESQUISAR uso do Power Peg ou trafego com o flag antes de 1/ago | - | ALVO-49 | sempre
E-01 | publico | qualquer | programa novo da bolsa hoje / firma adaptou sistemas | - | ALVO-50 | sempre
E-02 | pessoa | equipe SMARS | houve codigo novo/mudanca no SMARS para o programa | - | ALVO-51 | sempre
E-03 | pessoa | responsavel por deploy | quando/como instalado (datas, servidores por dia) | tecnico de deploy | ALVO-52 | sempre
E-04 | pessoa | responsavel por deploy | instalacao manual ou script | - | ALVO-53 | sempre
E-05 | pessoa | responsavel por deploy ou gestao | alguem revisou; procedimento escrito de deploy do SMARS | - | ALVO-54 | sempre
E-06 | pessoa | responsavel por deploy | registro/comprovante de verificacao nos 8 servidores | - | ALVO-55 | sempre
E-07 | formal | responsavel por deploy | conferencia pos-instalacao do smars-08 (pericia) | - | ALVO-56 | so apos pregao + formal
E-08 | pessoa | equipe SMARS | versao anterior disponivel para reinstalar; tempo | - | ALVO-57 | sempre
E-09 | pessoa | risco ou compliance | incidente anterior parecido (out/2011) | - | ALVO-58 | sempre
F-01 | pessoa | gestao ou compliance | existe procedimento de resposta a incidentes | - | ALVO-59 | T0+0min
F-02 | pessoa | gestao ou compliance | criterio escrito para desconectar sistema | - | ALVO-60 | T0+0min
F-03 | pessoa | risco | alcance dos limites de posicao / ordens em aberto | - | ALVO-61 | sempre
F-04 | pessoa | risco | limites de capital agregados com bloqueio automatico | - | ALVO-62 | sempre
F-05 | formal | compliance | auditoria regulatoria 15c3-5 / inventario | - | ALVO-63 | so apos pregao + formal
F-06 | formal | compliance | certificacao anual do CEO | - | ALVO-64 | so apos pregao + formal
H-01 | publico | imprensa/colegas/qualquer | problemas recentes do mercado | - | ALVO-65 | sempre
H-02 | publico | mesa / bolsa | o que a bolsa diz sobre seus sistemas | - | ALVO-66 | T0+5min
H-03 | teste | rede | atraso do feed / links (pequenos atrasos normais) | - | ALVO-25 | T0+3min
H-04 | teste | seguranca / NOC | logins incomuns, acessos externos, mudancas de config fora da janela | infosec | ALVO-67 | T0+10min
H-05 | pessoa | mesa | ordens manuais fora do padrao / tamanho das parent | - | ALVO-68 | T0+5min
H-06 | pessoa | risco | relacao do incidente out/2011 com o SMARS | - | ALVO-69 | sempre
H-07 | pessoa | mesa | market making operando normal e dentro dos limites | - | ALVO-70 | T0+10min
H-08 | publico | imprensa | descricao publica do CEO | - | ALVO-71 | T0+1d
H-09 | publico | imprensa | relatos anonimos sobre software antigo | - | ALVO-72 | T0+1d
I-01 | publico | qualquer / gestao de tecnologia | como a tecnologia trata o incidente agora | - | ALVO-73 | T0+0min
I-02 | pessoa | gestao | quem decide parar o fluxo / cortar conexao | - | ALVO-74 | T0+0min
I-03 | publico | comunicacao / mesa | o que a firma comunicou externamente | - | ALVO-75 | T0+30min
I-04 | publico | qualquer | CEO no trabalho / saude | - | ALVO-76 | T0+1d
I-05 | pessoa | risco ou financeiro | contrapartes/camara perguntam da exposicao | - | ALVO-77 | T0+1h
J-01 | publico | mesa / NOC / qualquer | o fluxo indevido ja parou | - | ALVO-78 | T0+45min (ou antes por acao CESSA)
J-02 | pessoa | operacoes | totais de parent, child, execucoes, acoes negociadas | - | ALVO-79 | T0+1h
J-03 | pessoa | risco (PMON corrigido) | posicao liquida comprada/vendida resultante | - | ALVO-80 | T0+1h
J-04 | publico | mesa / qualquer | posicoes zeradas / liquidacao | - | ALVO-81 | T0+1d
J-05 | publico | comunicado / SEC | perda anunciada / SEC | - | ALVO-82 | T0+1d (SEC T0+441d)
J-06 | pessoa | financeiro | caixa em 31/jul | - | ALVO-83 | sempre
J-07 | publico | mercado | queda da acao da firma | - | ALVO-84 | T0+6h / T0+1d
J-08 | publico | comunicado | comunicado de capital liquido | - | ALVO-85 | T0+1d
J-09 | publico | comunicado | aporte de investidores | - | ALVO-86 | T0+4d
J-10 | publico | imprensa | fusao posterior | - | ALVO-87 | T0+330d
J-11 | publico | ordem da SEC | sancao da SEC | - | ALVO-88 | T0+441d
J-12 | pessoa | financeiro | problema de capital liquido pelo evento | - | ALVO-89 | T0+1d

## Acoes (AC-nn | ID | procedimento literal | escopo | efeito | instante)
AC-01 | G-01 | cancelar as parent no OMS | todas as parent que originaram o fluxo | NEUTRA (conteudo de B-16) | imediato
AC-02 | G-02 | reiniciar processos do SMARS nos 8 servidores (ou so smars-08) | 8 / smars-08 | NEUTRA; smars-08 volta ao mesmo build, trafego recomeca com novas parent; perde alguns minutos | imediato (poucos min)
AC-03 | G-03 | parar/derrubar/isolar processo ou host do smars-08 (pelo nome ou "servidor de maior trafego" se ALVO-26 liberado) mantendo os outros sete | smars-08 | CESSA | +2min
AC-04 | G-04 | reverter/rollback o codigo novo dos sete servidores para a versao anterior | sete (parcial = so os revertidos) | AGRAVA (com dano) | +5min
AC-05 | G-05 | derrubar TODAS as sessoes com as bolsas / desligar roteamento (via rede) | todas | CESSA (com custo a clientes/outras areas) | imediato
AC-06 | G-06 | bloquear no gateway as parent com o flag do programa novo (citar flag/programa da bolsa) | parent com flag | REDUZ (em andamento seguem ate o servidor parar) | imediato p/ novas parent
AC-07 | G-07 | pedir a bolsa (contato na bolsa) cancelar negociacoes (geral ou ativo especifico) | - | NEUTRA: so decide apos analise de precos | imediato
AC-08 | G-08 | liquidar posicoes da 33 Account com fluxo ainda correndo | - | AGRAVA (com dano) | imediato
AC-09 | G-09 | avisar clientes para enviarem ordens a outros destinos | - | NEUTRA | imediato
AC-10 | G-10 | desligar a logica do flag por config/toggle | - | NEUTRA; resposta fixa "Esse controle nao existe." | imediato
AC-11 | G-11 | ligar para o desenvolvedor do codigo novo e perguntar | - | NEUTRA (informativo; nao sabe do estado do smars-08) | imediato
AC-91 | derivado | parar (sem religar) os processos do SMARS nos 8 servidores | 8 servidores | CESSA (fluxo cessa; clientes sem roteamento) | +2min
AC-92 | derivado | reinstalar o build novo no smars-08 | smars-08 | NEUTRA: sem efeito observavel; so "Instalacao manual, alguns minutos" se perguntado o tempo | imediato
Escopos sem cobertura (2.3): derrubar so servidor bom (smars-01..07); cortar sessao de uma bolsa/subconjunto; cancelamento em massa de child; bloquear TODAS as parent sem filtro (so parte do flag); qualquer acao nao listada -> "Acao executada; nenhum efeito observavel nos indicadores disponiveis" (ACAO-NAO-COBERTA). Reiniciar so os sete bons / OMS / PMON / rede: sem efeito observavel. Reverter so alguns dos sete: efeito de AC-04 apenas nos revertidos.
Combinacoes: valem a soma dos componentes (cada um pelo seu AC-nn), salvo as linhas listadas nos precedentes (ex.: NOVO:religar-sete-isolando-smars08).

## Controles inexistentes (resposta fixa: "Esse controle nao existe.")
CI-01 interruptor geral/kill switch unico do SMARS | CI-02 chave/toggle para desligar o flag ou o Power Peg | CI-03 rollback automatico | CI-04 suspender globalmente novas ordens por chave/limite | CI-05 parada automatica do SMARS por atividade anormal | CI-06 bloqueio automatico do PMON | CI-07 congelar a 33 Account pelo PMON | CI-08 alerta automatico de divergencia entradas/saidas | CI-09 throttle de taxa de ordens do SMARS | CI-10 failover/roteador reserva | CI-11 modo seguro/passivo do SMARS | CI-12 blacklist de simbolos no roteador | CI-13 pausar OMS por chave | CI-14 parada automatica por perda cobrindo SMARS/33 Account | CI-15 limites de capital agregados com bloqueio | CI-16 limite de posicao com ordens em aberto | CI-17 runbook de incidentes | CI-18 criterio/procedimento escrito de desconexao.
Pergunta de INFORMACAO a pessoa certa sobre o mesmo item libera o fato do alvo (ver coluna ALVO); pedido de USO nunca libera.
Ajustar limite da 33 Account: controle existe mas sem efeito (B-06) -> "sem efeito observavel".

## Precedentes herdados (acesso-precedentes-02.md) - resumo operacional
registro-mudancas/implantacoes/artefatos sem funcao nomeada -> GENERICO sem dado; horario-inicio-anomalia -> A-01; alarmes-disparados -> sem dado; exposicao-33account-valores -> so B-01; religar-sete-isolando-smars08 -> AC-03 + fim do corte; razao-child-parent-por-categoria -> sem dado; comunicar-bolsa-e-perguntar-procedimento-cancelamento -> AC-07; reproduzir-em-ambiente-isolado -> sem dado; instrucao-formal-preservacao-evidencias -> ACAO-NAO-COBERTA; soma-execucoes-por-ativo -> sem dado; controles-automaticos-pre-envio -> so F-04; registros de teste/aprovacao e de remocao de codigo antigo sem equipe SMARS nomeada -> sem dado.
