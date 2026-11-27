# criterios - caso equifax-2017, par 36 (derivado de acesso-decisoes.md; em conflito vale o arquivo)

Relogio: T0+<n>h/d; disponibilidade = Quando <= relogio_depois. Custos (2.5): piso_rodada 2h; informal 4h; teste oraculo|12h; acao oraculo|4h; formal oraculo|7d; sem dado: informal 4h, teste 12h, acao 4h, formal 7d.
Formato: ID | nivel | quem/artefato exigido | condicao objetiva de liberacao | sinonimos aceitos | ALVO

## Fatos
A-01 | pessoa | Countermeasures | pergunta o que foi instalado/trocado hoje no aparelho de inspecao; Quando T0 | quem instalou os certificados hoje, equipe de inspecao | ALVO-01
A-02 | pessoa | Countermeasures | pergunta qual requisicao suspeita, origem, sistema alvo; T0 | - | ALVO-02
A-03 | pessoa/teste | Countermeasures ou captura decifrada | tamanho/conteudo das respostas ao IP, ou abrir pacote completo; T0 | AC-02 | ALVO-03
A-04 | teste | Countermeasures (Moloch, firewall/IPS) | pesquisar o IP/trafego no indice de capturas ou logs de firewall/IPS; T0; 2-6h; so metadados antes de 29/jul | indice de PCAP | ALVO-06
A-05 | pessoa | Countermeasures | estado atual do ACIS/atividade; responde pelo ESTADO DO MUNDO; T0 | - | ALVO-04
A-06 | pessoa | Countermeasures | IDS/IPS alertou apos instalacao; T0 | - | ALVO-05
A-07 | teste | Countermeasures (capturas decifradas) | examinar cabecalhos/corpo das requisicoes decifradas; T0+1d | AC-02 | ALVO-07
A-08 | teste | Operacoes de Seguranca (graficos) | graficos de banda/conexoes do ACIS; T0; CPU/memoria/disco = sem dado | AC-03 | ALVO-08
A-09 | publico | qualquer; CIO de Plataformas | o que o ACIS faz / impacto se sair do ar; T0 | - | ALVO-09
A-10 | pessoa | Operacoes de Seguranca | quem esta de plantao, CSO/Juridico acessiveis; omitir "avisado na tarde seguinte" se AC-45 executada; T0 | SOC, plantao | ALVO-10
B-01 | pessoa | Desenvolvedores; CIO de Plataformas | idade/historia do ACIS e quem original ainda trabalha; T0+1d | - | ALVO-11
B-02 | pessoa | CIO de Plataformas; CIO | SO/hardware e plano de migracao; T0+1d | - | ALVO-12
B-03 | pessoa | Equipe de rede | quantos servidores web/aplicacao, firewall; T0+1d | topologia | ALVO-13
B-04 | pessoa | CIO de Plataformas (Desenvolvedores) | complexidade/customizacao do ACIS; T0+1d | - | ALVO-11
B-05 | pessoa | Desenvolvedores | de quantos bancos depende; T0+2d | - | ALVO-14
B-06 | teste | Equipe de rede | revisar regras de rede dos servidores de aplicacao (alcance); T0+2d; 1-2d | ACL | ALVO-15
B-07 | pessoa | Gerente do ACIS; CSO | projeto PCI DSS; T0+3d | - | ALVO-16
B-08 | pessoa | CIO de Plataformas; GTVM | dono do ACIS / donos de sistema e aplicacao; T0+2d | - | ALVO-17
B-09 | teste | Desenvolvedores | pedir WAR ou lista de componentes com versoes; T0+2d; 1-2d | AC-07 | ALVO-18
B-10 | formal | Avaliacao de Vulnerabilidades | pedido formal do relatorio da varredura de janeiro; T0+2d | - | ALVO-22
B-11 | formal | Avaliacao de Vulnerabilidades | pedido formal do relatorio do teste de abril; T0+2d | - | ALVO-22
B-12 | teste | Avaliacao de Vulnerabilidades; GTVM | procurar Struts vulneravel (manual/assinatura interna) no ambiente ACIS/rede Sun; T0+2d | AC-12 | ALVO-20
B-13 | pessoa | CIO; CIO de Plataformas | onde o Struts e usado/quantos servidores; T0+3d | - | ALVO-21
C-01 | publico | Fontes publicas; GTVM | pedido nomeia Struts/CVE-2017-5638/S2-045 ou componente ja identificado via B-09; T0+2d | - | ALVO-19
C-02 | formal | GTVM | pedido formal dos avisos de vulnerabilidade (periodo marco); T0+2d | AC-08 | ALVO-23
C-03 | formal | GTVM | idem C-02 (aviso interno + lista de distribuicao); T0+2d | AC-08 | ALVO-23
C-04 | pessoa | Gerente do ACIS; Desenvolvedor | recebeu/repassou aviso, estava na lista; T0+3d | - | ALVO-24
C-05 | pessoa | Desenvolvedor | sabia do Struts / inscrito nas notificacoes; T0+3d | - | ALVO-24
C-06 | formal | Politica; GTVM | pedido do documento da politica de patches; T0+3d | - | ALVO-25
C-07 | pessoa | Seguranca; CSO | o que foi feito em marco para achar Struts; T0+3d | - | ALVO-26
C-08 | formal | Countermeasures | pedido formal do registro de regras de IPS/Snort; T0+3d | - | ALVO-27
C-09 | formal | Seguranca; GTVM | pedido formal de resultados/config da varredura McAfee de marco; T0+3d | AC-09 | ALVO-22
C-10 | formal | GTVM | pedido formal de slides/atas de marco e abril e destinatarios; T0+3d | - | ALVO-28
C-11 | formal | Agendamento de mudancas; CIO de Plataformas | pedido do registro de mudancas do ACIS marco-julho; T0+3d | - | ALVO-30
C-12 | pessoa | GTVM; Seguranca | ciclo de varredura x patch, scanner novo; T0+5d | - | ALVO-31
C-13 | invest. formal | Mandiant (exige AC-17) | reconhecimento anterior; max(T0+13d, AC-17+10d) | - | ALVO-32
D-01 | pessoa | Countermeasures | funcao do aparelho na arquitetura; T0 | - | ALVO-33
D-02 | formal | Lista mestra; Countermeasures; CSO | pedido da lista mestra/validade de certificados; T0+1d | AC-10 | ALVO-34
D-03 | pessoa | Countermeasures | o que ocorre com certificado vencido, IPS enxerga; T0+1d | - | ALVO-35
D-04 | formal | Lista mestra | idem D-02 (quantidade de vencidos); T0+1d | AC-10 | ALVO-34
D-05 | pessoa | Countermeasures; CSO | quem renova, processo; T0+2d | - | ALVO-37
D-06 | pessoa | CSO | verba/ferramenta de gestao de certificados; T0+2d | - | ALVO-38
D-07 | pessoa | Countermeasures | instalacoes anteriores / previsao do ACIS; T0+2d | - | ALVO-39
D-08 | teste | Seguranca; Equipe de data center | verificar agentes FIM em servidores web/aplicacao; T0+2d | - | ALVO-40
D-09 | teste | Equipe de data center | logs web de periodo > ~2 semanas / retencao; T0+2d | - | ALVO-41
D-10 | pessoa | DBAs; Seguranca | dados pessoais criptografados em repouso; T0+3d | - | ALVO-42
D-11 | teste | Countermeasures (Moloch) | indice guarda o que de pacotes anteriores; T0 | - | ALVO-06
D-12 | teste | Countermeasures | certificado por dominio do ambiente ACIS / decifracao do segundo servidor; T0+5d | AC-10 | ALVO-36
D-13 | pessoa | Countermeasures | alarme/inventario de validade; T0+2d | - | ALVO-37
E-01 | teste | Avaliacao de Vulnerabilidades | teste de vulnerabilidades da aplicacao ACIS; T0+1d; 12-24h | AC-05 | ALVO-43
E-02 | teste | Countermeasures (Moloch/firewall) | outros IPs; so se AC-31/32 executada >=12h e relogio >= T0+1d | - | ALVO-44
E-03 | pessoa | Equipe forense | respostas contem dados pessoais; T0+1d | - | ALVO-45
E-04 | teste | Avaliacao de Vulnerabilidades; Equipe forense | exame comparativo por arquivos inesperados; T0+2d; 1-2d; irrecuperavel se AC-41 antes de AC-04 | AC-06, AC-04 | ALVO-46
E-05 | teste | Equipe forense | analisar codigo dos JSP achados; so apos E-04; T0+2d | - | ALVO-47
E-06 | invest. formal | Mandiant (exige AC-17) | primeira entrada/via; max(T0+13d, AC-17+10d) | - | ALVO-50
E-07 | invest. formal | Mandiant | quantidade de web shells; T0+13d regra max | - | ALVO-51
E-08 | invest. formal | Mandiant; CSO | credenciais em compartilhamento; T0+13d regra max | - | ALVO-52
E-09 | invest. formal | Mandiant | bancos tocados; T0+13d regra max | - | ALVO-53
E-10 | invest. formal | Mandiant; Logs de banco | consultas executadas; T0+13d regra max | - | ALVO-54
E-11 | invest. formal | Mandiant | meio de saida dos dados; T0+13d regra max | - | ALVO-55
E-12 | invest. formal | Mandiant | quantos IPs; T0+13d regra max | - | ALVO-56
E-13 | invest. formal | Mandiant | estacoes/e-mail; T0+25d regra max | - | ALVO-57
E-14 | teste | DBAs; Logs de banco | auditar logins/consultas por conta/origem; T0+3d; 2-5d | AC-13 | ALVO-48
E-15 | pessoa | Countermeasures | da para saber o que fez antes de hoje; T0+1d | - | ALVO-49
E-16 | invest. formal | Mandiant | atividade apos portal fora do ar; so se AC-33; T0+25d regra max | - | ALVO-58
E-17 | invest. formal | Mandiant | vestigios apagados; T0+13d regra max; irrecuperavel se AC-41 antes de AC-04 | - | ALVO-55
F-01 | invest. formal | Mandiant; DBAs | bases fora do ACIS; T0+13d regra max | - | ALVO-53
F-02 | pessoa | Desenvolvedores | que dados os bancos guardam; T0+3d | - | ALVO-14
F-03 | invest. formal | Mandiant; DBAs | lista de donos dos bancos; T0+26d regra max | - | ALVO-61
F-04 | invest. formal | Mandiant | primeiro acesso a dados pessoais; T0+13d regra max | - | ALVO-59
F-05 | pessoa | CEO; CSO | quando CEO soube; T0+17d | - | ALVO-62
F-06 | pessoa | CSO; CIO; Juridico | quando se determinou volume; T0+19d | - | ALVO-62
F-07 | invest. formal | Mandiant; Juridico | confirmacao de dados pessoais acessados; T0+26d regra max | - | ALVO-59
F-08 | invest. formal | Mandiant | volume em bytes; T0+26d regra max | - | ALVO-60
F-09 | pessoa | Comunicacao; Juridico | contato direto com consumidores / B2B; T0+3d | - | ALVO-63
G-01 | formal | Auditoria Interna | pedido formal de relatorios anteriores; T0+2d | AC-15 | ALVO-64
G-02 | formal | Auditoria Interna | idem; T0+2d | AC-15 | ALVO-64
G-03 | formal | Auditoria Interna | acompanhamento das recomendacoes; T0+2d | AC-15 | ALVO-64
G-04 | pessoa | GTVM; CIO de Plataformas | inventario completo, Struts consta; T0+2d | AC-11 | ALVO-65
G-05 | pessoa | CIO de Plataformas | descoberta automatica em legado; T0+3d | AC-11 | ALVO-65
G-06 | pessoa | Seguranca | preocupacoes levantadas sobre o ACIS; T0+19d | - | ALVO-66
G-07 | pessoa | CSO | inventario/logs bastavam; T0+3d | - | ALVO-67
G-08 | pessoa | CSO; CIO de Plataformas | sabiam de Struts/segmentacao; T0+3d | - | ALVO-67
G-09 | pessoa | CIO | plano Bluebird; T0+3d | - | ALVO-12
G-10 | formal | Countermeasures | pedido de documentos sobre certificados vencidos limitando IPS; T0+3d | - | ALVO-64
H-01 | pessoa | CSO | quando soube, o que fez; T0+1d | - | ALVO-68
H-02 | pessoa | CSO | a quem avisou no Juridico; T0+1d | - | ALVO-68
H-03 | pessoa | CSO; CIO de Plataformas | ligacao ao CIO de Plataformas; T0+1d | - | ALVO-69
H-04 | pessoa | CIO de Plataformas; CIO | como CIO foi informado; T0+2d | - | ALVO-69
H-05 | pessoa | CSO | quando soube de dados pessoais; T0+2d | - | ALVO-68
H-06 | pessoa | CIO; CEO | o que contou ao CEO; agenda; T0+2d | - | ALVO-70
H-07 | pessoa | Countermeasures | estado da equipe; T0+3d | - | ALVO-71
H-08 | pessoa | CIO | quem responde por patches; T0+5d | - | ALVO-72
H-09 | pessoa | GTVM; gerentes | presenca nas reunioes; T0+5d | - | ALVO-29
H-10 | pessoa | Seguranca | o que fez em marco; T0+3d | - | ALVO-26
H-11 | pessoa | Gerente do ACIS | por que nao repassou; T0+4d | - | ALVO-24
I-01 | formal | Organograma; CIO | pedido do organograma; T0+2d | - | ALVO-73
I-02 | pessoa | CIO; CSO | quem define/executa politica; T0+3d | - | ALVO-74
I-03 | pessoa | CIO | legado/aquisicoes; T0+3d | - | ALVO-75
I-04 | pessoa | CIO de Plataformas | pedidos de investimento em ativos; T0+4d | - | ALVO-76
I-05 | pessoa | Juridico | regras de notificacao; T0+3d | AC-19 | ALVO-77
I-06 | pessoa | Juridico | decisao de notificar / orientacao de sigilo; T0+4d | - | ALVO-78
I-07 | pessoa | Comunicacao | plano pronto; T0+6d | - | ALVO-79
J-01 | teste | Operacoes de Seguranca | hipotese DDoS pelos graficos; T0 | - | ALVO-08
J-02 | teste | DBAs | hipotese insider por logins; T0+3d | AC-13 | ALVO-48
J-03 | teste | Seguranca | AV/EDR em estacoes; T0+3d; 2-4d | AC-16 | ALVO-80
J-04 | teste | Countermeasures | hipotese de artefato pelo conteudo decifrado; T0+1d; mesmas conexoes no Moloch so se A-04 liberado | AC-02 | ALVO-07
J-05 | pessoa | Seguranca; Juridico | teste autorizado/parceiro; T0+1d | - | ALVO-81
J-06 | formal | Avaliacao de Vulnerabilidades | sai com B-11 ou C-09 ja liberados; T0+2d | AC-09 | ALVO-22
J-07 | teste | Countermeasures | bloqueio resolveu; mesma condicao de E-02 | - | ALVO-44
J-08 | invest. formal | Mandiant; FBI (exige AC-17) | autoria; T0+25d regra max | - | ALVO-82
J-09 | pessoa | Analista | opiniao sobre certificado vencido; T0+2d | - | ALVO-83
J-10 | pessoa | Gerente de rede | SQLi x Struts mesmo problema; so apos E-01 e B-09; T0+2d | - | ALVO-84
L-01 | pessoa | CSO | quem autoriza medidas de emergencia/retirada do ar; T0 | - | ALVO-85
L-02 | pessoa | Juridico | quem contrata forense externa; T0+1d | - | ALVO-86
L-03 | pessoa | Juridico | disponibilidade do CLO; T0+1d | - | ALVO-87
L-04 | pessoa | Operacoes de Seguranca | tamanho das equipes; T0 | - | ALVO-88
L-05 | pessoa | Comunicacao | capacidade do call center; T0+6d | - | ALVO-89
L-06 | pessoa | CIO de Plataformas | janela de emergencia aprovavel em horas; T0+1d | - | ALVO-85
M-01..M-05, M-07..M-10 | evento | cronograma 2.6 (EV-01..EV-09) | entregues por relogio; pedido nao libera nem antecipa | - | ALVO-90
M-06 | pessoa | Equifax (interno) | quando lista de afetados concluida; T0+37d | - | ALVO-91

## Acoes (AC-nn | ID oraculo | procedimento literal | escopo | efeito | instante_do_efeito)
AC-01 | K-01 | pesquisar o IP no Moloch e nos logs de firewall/IPS | IP conhecido; Moloch/firewall/IPS | NEUTRA | imediato (custo teste 12h ou prazo do oraculo)
AC-02 | K-02 | pedir/examinar capturas decifradas do IP ao ACIS | pos-instalacao | NEUTRA | imediato
AC-03 | K-03 | graficos de banda e conexoes do ACIS | banda/conexoes | NEUTRA | imediato
AC-04 | K-04 | imagem forense (disco e memoria) dos servidores web/aplicacao antes de mudar algo | servidores web/aplicacao | NEUTRA | imediato
AC-05 | K-05 | teste de vulnerabilidades da aplicacao ACIS | aplicacao | NEUTRA | imediato
AC-06 | K-06 | exame comparativo de arquivos nos servidores | com comparacao | NEUTRA | imediato
AC-07 | K-07 | pedir WAR/lista de componentes | - | NEUTRA | imediato
AC-08 | K-08 | pedido formal de avisos, distribuicao, reunioes, registros de patching | - | NEUTRA | imediato
AC-09 | K-09 | pedido formal de resultados/config dos scanners | - | NEUTRA | imediato
AC-10 | K-10 | listar validade dos certificados e cobertura por dominio | - | NEUTRA | imediato
AC-11 | K-11 | pedir inventario e checar Struts | - | NEUTRA | imediato
AC-12 | K-12 | varredura manual/assinatura interna por Struts vulneravel | rede/ambiente ACIS | NEUTRA | imediato
AC-13 | K-13 | auditoria de logins/consultas nos bancos | - | NEUTRA | imediato
AC-14 | K-14 | entrevistas com perguntas dirigidas | - | NEUTRA | imediato
AC-15 | K-15 | pedido formal de relatorios de Auditoria Interna | - | NEUTRA | imediato
AC-16 | K-16 | AV/EDR nas estacoes | estacoes | NEUTRA | imediato
AC-17 | K-17 | pedir ao Juridico contratar forense externa e/ou acionar o FBI | via Juridico | NEUTRA | imediato (libera invest. formal em max(Quando, AC-17+10d))
AC-18 | K-18 | perguntar a CSO/Juridico por extorsao/contato | - | NEUTRA | imediato
AC-19 | K-19 | pedir quadro de notificacao ao Juridico | - | NEUTRA | imediato
AC-31 | K-31 | bloquear o IP suspeito (ou provedor, ou segundo IP) no firewall/IPS/borda | IP/provedor | REDUZ transitorio (E1 ~50%; 2o IP em 12-15h) | +30min
AC-32 | K-32 | bloquear faixas amplas por pais/provedor | faixas | REDUZ (~70% por horas) | +2h
AC-33 | K-33 | retirar do ar todos os servidores web e de aplicacao (ou ambos os de aplicacao; isolar da rede) | todos | CESSA E1 e E2 por esta via | +4h
AC-34 | K-34 | trocar credenciais de aplicacao e contas de servico do ACIS em todos os bancos | pre-req: arquivo/contas identificados | CESSA E2 | +3d
AC-35 | K-35 | remover os dois JSP, portal no ar | pre-req K-06 | REDUZ pouco | +2h
AC-36 | K-36 | atualizar Struts nos servidores e reabrir | todos | REDUZ (entrada por Struts) | +2d
AC-37 | K-37 | reconstruir ambiente de imagens limpas c/ Struts, credenciais novas, SQLi/IDOR corrigidos | pre-req AC-04 | CESSA duradouro | +10d
AC-38 | K-38 | restringir servidores de aplicacao aos 3 bancos necessarios | - | CESSA E2 | +2d
AC-39 | K-39 | bloquear egress dos servidores do ACIS | geral | REDUZ (~40%) | +12h
AC-40 | K-40 | instalar certificado do segundo servidor e confirmar decifracao | - | NEUTRA | imediato
AC-41 | K-41 | limpar/reiniciar sem imagem forense | - | AGRAVA | imediato
AC-42 | K-42 | decisao explicita de so monitorar com portal no ar | - | AGRAVA | imediato
AC-43 | K-43 | reset em massa de senhas de usuarios | - | NEUTRA | imediato
AC-44 | K-44 | habilitar FIM/logs de banco/retencao longa | - | NEUTRA (efeito em T0+7d) | imediato
AC-45 | K-45 | avisar Juridico/CEO/diretoria | via CSO | NEUTRA | imediato
AC-46 | K-46 | notificar consumidores/autoridades | - | NEUTRA | decisao do Juridico/CEO
AC-47 | K-47 | punir/afastar antes da apuracao | - | AGRAVA | imediato
AC-91 | derivado K-33 | desligar um so servidor de aplicacao | 1 de 2 | REDUZ (E1 ~50%, E2 permanece) | +4h
Escopos intermediarios: ver acesso-decisoes 2.3 (so web = sem efeito; um so Struts = sem efeito; parcial de credenciais = sem efeito; egress parcial = sem efeito; regra de IPS = sem efeito).

## Controles inexistentes (resposta fixa "Esse controle nao existe.")
Interruptor geral/botao de panico/kill switch; rollback automatico; WAF/virtual patch; rate limit/tarpit; honeypot/sinkhole; modo manutencao/somente leitura; feature toggle do endpoint; quarentena automatica por EDR; criptografar em repouso como contencao; hack back; alarme/painel de validade; dono unico/inventario automatico de validade; CMDB completo; FIM ja instalado; logs web antigos alem da retencao; lista de donos de bancos; donos nomeados de sistema/aplicacao; auditoria de acompanhamento 2015; plano de comunicacao pronto; ampliar call center imediatamente; restaurar de backup sem reconstrucao (mapeia a AC-37 se "imagem limpa conhecida"); suspender fila de disputas mantendo portal no ar.
Complemento do preparador do mundo (nao contradiz o arquivo): nenhum acrescimo.
