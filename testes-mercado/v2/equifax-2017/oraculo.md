# Oráculo: banco de fatos (agente Mundo)

**Regra: o que não está aqui é desconhecido; perguntas não cobertas recebem "não sei / não há dado"; ações tomadas pelo engenheiro têm os efeitos descritos aqui.**

Convenções
- T0 = sábado 29 de julho de 2017, por volta das 21h30 (horário de Atlanta, Geórgia), logo depois que a equipe de Countermeasures instalou um lote de certificados digitais na ferramenta de inspeção de tráfego do ambiente do portal de disputas de consumidores (ACIS) e viu requisições suspeitas. O engenheiro é membro da equipe de segurança da informação, de plantão ou chamado nesse fim de semana, com autoridade para pedir logs, capturas de tráfego, inventário, resultados de scanners e depoimentos às equipes de Segurança e de TI, para propor bloqueios e para recomendar medidas à Segurança (CSO) e à diretoria. Mudanças em produção do ACIS exigem aprovação do dono de negócio e de TI (o CSO pode determinar medidas de emergência). Dia 0 = 29/jul/2017. T0+n d = n dias depois (T0+1d = domingo 30/jul).
- Acesso: **público** (qualquer pessoa informada na empresa sabe); **pessoa certa** (só a pessoa/função indicada, se perguntada diretamente; resposta em 0 a 2 dias); **teste** (só aparece depois que o engenheiro pede a análise, o scan, a captura ou a inspeção específica; prazo em "Quando" e na seção K); **formal** (documento, registro ou relatório obtido por pedido formal; 2 a 7 dias); **investigação formal** (resultado da perícia forense externa, de auditoria de toda a rede ou de órgão externo; 7 a 25 dias).
- Funções disponíveis para consulta: equipe de Countermeasures (instalação de certificados, IDS/IPS, captura de pacotes); equipe de Operações de Segurança Cibernética; GTVM (Global Threat and Vulnerability Management: alertas e varreduras de vulnerabilidades); equipe de Avaliação de Vulnerabilidades; CSO e CIO de Plataformas Corporativas Globais (responsável pelo ACIS); CIO da empresa; desenvolvedores e gerentes do ACIS; equipe de rede e de data center de Alpharetta; Departamento Jurídico (Chief Legal Officer, em férias até 7/ago); Auditoria Interna; Relações com Investidores/Comunicação; FBI e Mandiant (se acionados).
- O Mundo responde só o que foi perguntado. Respostas de pessoas são curtas e na voz de quem as dá. Siglas: ACIS = sistema de disputas de consumidores; SSLV = aparelho de inspeção de tráfego cifrado (SSL Visibility); IDS/IPS = detecção/prevenção de intrusão; GTVM = Global Threat and Vulnerability Management; FIM = monitoramento de integridade de arquivos; PII = dados pessoais; JSP = página de servidor Java; WAR = pacote de implantação de aplicação Java; Moloch = índice de capturas de pacotes.
- Relógio: seção K (prazos por ação). Prazo máximo da fase de testes: T0+30d (28/ago). Eventos posteriores entram como públicos na seção M.

---

## A. O evento e a situação em T0

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| A-01 | Às 21h00 de sábado 29/jul, a equipe de Countermeasures instalou 67 certificados digitais novos no aparelho SSLV do data center de Alpharetta, onde fica o ambiente do ACIS. O lote repunha certificados vencidos, parte de um projeto de atualização iniciado no começo de 2017 e sem relação declarada com qualquer incidente. | T0 | Countermeasures | pessoa certa |
| A-02 | Quase imediatamente depois da instalação, a equipe viu nos pacotes decifrados uma requisição suspeita, vinda de um endereço IP na China, dirigida ao ACIS. A empresa não tem operação na China. | T0 | Countermeasures | pessoa certa |
| A-03 | Analisado o pacote completo e as requisições recentes do mesmo endereço, a maior parte das respostas do servidor passava de 10 MB, possivelmente com imagens de documentos ligados a investigações de crédito. | T0 | Countermeasures | pessoa certa |
| A-04 | No Moloch, a busca pelo IP mostra tentativas persistentes de contato com o portal desde 25/jul/2017 (metadados de conexão: origem, destino, horário, tamanho). Para as conexões anteriores a 29/jul o conteúdo está cifrado e não pode ser lido. | T0 | Moloch | teste (buscar no Moloch) |
| A-05 | O ACIS permanece no ar e acessível pela internet. Nada indica, na noite de T0, que a atividade tenha parado. | T0 | Countermeasures | pessoa certa |
| A-06 | Depois da instalação dos certificados, o IDS/IPS que fica atrás do aparelho SSLV não registrou aumento súbito de alertas para essas requisições. | T0 | Countermeasures | pessoa certa |
| A-07 | Nos pacotes decifrados as requisições do endereço suspeito ao ACIS são pedidos HTTP bem formados; os cabeçalhos não identificam um navegador de consumidor comum. | T0+1d | Countermeasures | teste (inspecionar capturas) |
| A-08 | O volume geral de tráfego do ACIS em T0 está dentro da faixa habitual para um sábado à noite; não há pico de conexões nem de banda de entrada. | T0 | Operações de Segurança | teste (ver gráficos de rede) |
| A-09 | O ACIS é o sistema pelo qual milhões de consumidores por ano contestam informações do próprio relatório de crédito. Se o portal sai do ar, os pedidos passam a chegar por telefone/correio e o call center é acionado. | T0 | Público; CIO de Plataformas | público |
| A-10 | Em T0 é fim de semana: a equipe de plantão de segurança é pequena; o CSO não está presente na noite de T0 (só será avisado na tarde de 30/jul); o Chief Legal Officer está de férias. | T0 | Operações de Segurança | pessoa certa |

## B. O portal de disputas (ACIS) e seu ambiente

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| B-01 | O ACIS foi construído nos anos 1970 para atender a lei de relatórios de crédito (FCRA) e foi alterado muitas vezes. Duas pessoas da equipe original de desenvolvimento ainda trabalham na empresa. | T0+1d | Desenvolvedores; CIO de Plataformas | pessoa certa |
| B-02 | O ACIS roda em servidores Sun com sistema Solaris, no data center de Alpharetta ("servidores Sun"). A empresa tem menos de 200 servidores Sun entre milhares de servidores; há um plano de migração para um data center novo (Bluebird), com prazo total de 3 a 5 anos. | T0+1d | CIO de Plataformas; CIO | pessoa certa |
| B-03 | O ambiente do ACIS tem dois servidores web, com firewall no perímetro, e dois servidores de aplicação. | T0+1d | Equipe de rede | pessoa certa |
| B-04 | A aplicação é customizada, com muitos componentes (pilha de aplicação, banco, middleware, SO, rede). O CIO de Plataformas diz que a empresa tem sorte de ainda ter os desenvolvedores originais. | T0+1d | CIO de Plataformas | pessoa certa |
| B-05 | Para funcionar, a aplicação precisa de acesso a 3 bancos de dados. | T0+2d | Desenvolvedores | pessoa certa |
| B-06 | Os servidores de aplicação do ACIS não têm segmentação de rede em relação ao restante da rede corporativa: um servidor de aplicação comprometido pode alcançar outros bancos e servidores internos, inclusive de outros países. | T0+2d | Equipe de rede | teste (revisar regras de rede) |
| B-07 | O ACIS tem um projeto em andamento para conformidade com o padrão PCI DSS, iniciado em ago/2016 e previsto para terminar em ago/2017; está atrasado. | T0+3d | Gerente do ACIS; CSO | pessoa certa |
| B-08 | A diretoria executiva responsável pelo ACIS é o CIO de Plataformas Corporativas Globais (vice-presidente sênior). Os papéis formais de "dono do sistema" e "dono da aplicação" do ACIS não estavam preenchidos com nomes na documentação de política. | T0+2d | CIO de Plataformas; GTVM | pessoa certa |
| B-09 | O pacote WAR da aplicação ACIS, fornecido pelos desenvolvedores, contém o framework Apache Struts 2 em versão anterior à 2.3.32 / 2.5.10.1. | T0+2d | Desenvolvedores | teste (obter e inspecionar o WAR) |
| B-10 | Uma varredura de 25/jan/2017 havia identificado uma outra vulnerabilidade de Struts no ACIS, marcada como corrigida depois. | T0+2d | Avaliação de Vulnerabilidades | formal |
| B-11 | Um teste de vulnerabilidades do ACIS feito em abril/2017 não encontrou vulnerabilidades pendentes. | T0+2d | Avaliação de Vulnerabilidades | formal |
| B-12 | Um segundo servidor do ambiente ACIS também roda uma versão vulnerável do Struts; para o domínio desse servidor nenhum certificado estava instalado no SSLV, logo não há inspeção do seu tráfego cifrado. | T0+2d | Avaliação de Vulnerabilidades | teste (revisão manual dos servidores) |
| B-13 | O Struts é usado só no ambiente Sun/Solaris; ninguém consegue dizer quantos dos servidores Sun o usam nem em que versões. | T0+3d | CIO; CIO de Plataformas | pessoa certa |

## C. Alerta de vulnerabilidade e tentativas de correção (fev. a abr. 2017)

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| C-01 | Em 7/mar/2017 a Apache divulga publicamente uma falha crítica do Struts 2 (CVE-2017-5638, S2-045), que permite execução remota de código por qualquer pessoa na internet, sem autenticação; a correção é a versão 2.3.32 ou 2.5.10.1. A pontuação de criticidade (CVSS) é 10,0. Ferramentas de exploração são publicadas no mesmo dia. | T0+2d | GTVM; fontes públicas | público |
| C-02 | Em 8/mar/2017, às 19h31, o US-CERT (governo dos EUA) envia aviso sobre a falha à caixa da equipe GTVM e ao CSO da época. | T0+2d | GTVM | formal |
| C-03 | Em 9/mar, às 9h31, o GTVM envia o aviso à lista de distribuição "GTVM Alerts", com cerca de 430 pessoas e listas, com o texto: crítico, explorado ativamente, "requer correção em 48 horas conforme a política de segurança", com as versões a instalar. | T0+2d | GTVM | formal |
| C-04 | O desenvolvedor do ACIS que sabia que a aplicação usava Struts não estava na lista GTVM Alerts. O gerente dele estava na lista, recebeu o e-mail e não o repassou ao desenvolvedor nem à equipe. | T0+3d | Gerente do ACIS; desenvolvedor | pessoa certa |
| C-05 | Pela política, os desenvolvedores devem assinar por conta própria as notificações dos fornecedores; esse desenvolvedor não estava inscrito nas notificações da Apache. | T0+3d | Desenvolvedor | pessoa certa |
| C-06 | A Política de Gerenciamento de Patches (versão 2016): correção crítica em 48 h; o GTVM avisa por e-mail à lista; o dono de sistema e o dono de aplicação devem saber que software usam e avisar o dono de negócio, que aprova a janela; depois da correção a Segurança deve fazer nova varredura em 48 h. Para o ACIS os papéis de dono de sistema e de aplicação não tinham nomes; ninguém foi designado a aplicar a correção. | T0+3d | Política; GTVM | formal |
| C-07 | Ainda em 9/mar a Segurança rodou uma varredura de componentes de código aberto para achar sistemas com Struts afetado: não encontrou nenhum. Um gerente sênior de Segurança explica que a varredura foi feita no diretório raiz e o Struts estava em um subdiretório. | T0+3d | Segurança; CSO | pessoa certa |
| C-08 | Em 14/mar a equipe de Emerging Threats publicou uma regra Snort para detectar exploração do Struts e Countermeasures a instalou nos IDS/IPS no mesmo dia; várias tentativas foram bloqueadas nesse dia. Esses IDS/IPS ficam atrás do SSLV e só analisam tráfego que o SSLV conseguiu decifrar. | T0+3d | Countermeasures | formal |
| C-09 | Em 15/mar a empresa recebeu da McAfee uma assinatura para achar versões vulneráveis do Struts e a rodou duas vezes no McAfee Vulnerability Manager contra 958 endereços IP externos: nenhuma instância vulnerável encontrada. | T0+3d | Segurança; GTVM | formal |
| C-10 | Em 16/mar, na reunião mensal do GTVM, os slides disseram que a falha estava sendo explorada e pediram a atualização para 2.3.32 ou 2.5.10.1; os slides foram enviados aos mesmos 430 destinatários. O tema constou de novo em abril e não voltou nas reuniões seguintes. | T0+3d | GTVM | formal |
| C-11 | Nenhum registro mostra pedido de agendamento de janela de patch, de downtime ou de correção para o ACIS entre março e 29/jul. A versão do Struts no ACIS só foi atualizada depois da descoberta. | T0+3d | Agendamento de mudanças; CIO de Plataformas | formal |
| C-12 | A varredura de vulnerabilidades da empresa é global, mas a aplicação de patches é regional; o ciclo de varredura é repetível e o de patches não era. Um novo scanner foi aprovado em 2016 com verba em 2017 e só ficou operacional para sistemas externos em junho ou julho de 2017; não era usado quando a falha do Struts foi anunciada. | T0+5d | GTVM; Segurança | pessoa certa |
| C-13 | Em 10/mar/2017 (hoje conhecido pela perícia) alguém rodou o comando "whoami" contra servidores da empresa, aparentemente procurando servidores vulneráveis; a perícia não achou ligação direta com a atividade iniciada em maio. | T0+13d | Mandiant | investigação formal |

## D. Ferramentas de segurança: inspeção de tráfego, certificados, logs

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| D-01 | O SSLV decifra o tráfego HTTPS que vai ao ACIS e o entrega ao IDS/IPS e aos servidores; é o único ponto em que o conteúdo cifrado pode ser inspecionado. Os IDS/IPS estão atrás dele. | T0 | Countermeasures | pessoa certa |
| D-02 | Pela lista mestra de certificados vencidos (posição de 29/jul), o certificado do SSLV para o domínio do ACIS (ai.equifax.com) venceu em 31/jan/2016. Um gerente de Countermeasures lembra que "o do portal tinha vencido por volta de novembro de 2016"; o CSO diz que acreditava ser um certificado novo. | T0+1d | Lista mestra; Countermeasures; CSO | formal |
| D-03 | Com o certificado vencido, a configuração padrão do SSLV deixa o tráfego passar sem decifrar. O IDS/IPS não analisa tráfego cifrado. Não há alarme para essa situação. | T0+1d | Countermeasures | pessoa certa |
| D-04 | A lista mestra de certificados vencidos em 29/jul tem ao menos 324 certificados vencidos; 79 deles são de dispositivos que monitoram domínios críticos para o negócio. | T0+1d | Lista mestra | formal |
| D-05 | A manutenção dos certificados é "individual": cada responsável por uma aplicação atualiza o certificado dela. Não há dono único do processo, nem inventário automático de validade. Um funcionário de segurança escreveu, antes de 29/jul, que era preciso definir quem cuida dos certificados e criar e validar um processo de atualização. | T0+2d | Countermeasures; CSO | pessoa certa |
| D-06 | Em 2016 o CSO obteve verba para uma ferramenta comercial de gestão de certificados; a integração estava em fase inicial em 29/jul. | T0+2d | CSO | pessoa certa |
| D-07 | Antes de 29/jul a equipe já havia instalado centenas de certificados novos sem problemas; o do ACIS estava previsto para 29/jul. | T0+2d | Countermeasures | pessoa certa |
| D-08 | Os servidores web e de aplicação do ACIS não têm FIM (monitoramento de integridade de arquivos). | T0+2d | Segurança; equipe de data center | teste (verificar agentes instalados) |
| D-09 | Os logs dos servidores web do ACIS ficam 14 dias em armazenamento acessível e 30 dias online; logs antigos de acesso aos servidores web de antes de ~1 a 2 semanas não existem. | T0+2d | Equipe de data center | teste (pedir logs mais antigos) |
| D-10 | Os dados pessoais nos bancos consultados (nome, número de seguro social, nascimento, endereço) não estão criptografados em repouso. | T0+3d | DBAs; Segurança | pessoa certa |
| D-11 | Há um índice Moloch de capturas de pacotes dos últimos dias na entrada do ACIS; os pacotes anteriores a 29/jul que passaram cifrados têm só metadados. | T0 | Countermeasures | teste (buscar no Moloch) |
| D-12 | O SSLV só tem certificado instalado para um dos domínios do ambiente ACIS (o do servidor principal); o do segundo servidor foi instalado em 3/ago. | T0+5d | Countermeasures | teste |
| D-13 | Sobre a lista de certificados vencidos: nenhum alarme, relatório ou painel avisava a equipe de segurança sobre os vencidos; a lista foi montada à mão em 2017. | T0+2d | Countermeasures | pessoa certa |

## E. Atividade do atacante: o que a análise técnica mostra

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| E-01 | Teste de vulnerabilidades do ACIS em 30/jul (manhã): o código do ACIS tem falhas de injeção de SQL e de referência direta a objeto (IDOR), que permitem recuperar dados de banco e acessar dados sem autenticação adequada. | T0+1d | Avaliação de Vulnerabilidades | teste (testar o ACIS) |
| E-02 | Em 30/jul aparecem requisições suspeitas ao ACIS de um segundo IP, de um provedor alemão arrendado a um provedor chinês, depois do bloqueio do primeiro IP. | T0+1d | Countermeasures | teste (pesquisar no Moloch) |
| E-03 | Em 30/jul a equipe forense conclui que os dados enviados pelas respostas provavelmente contêm dados pessoais de consumidores. | T0+1d | Equipe forense | pessoa certa |
| E-04 | Na reunião de 31/jul, 7h, a Avaliação de Vulnerabilidades informa que um arquivo JSP inesperado foi inserido no ACIS por injeção de SQL; é uma web shell (página de servidor que executa comandos enviados pelo atacante). Depois da reunião acha-se um segundo JSP inesperado. As duas máquinas são imageadas na hora. | T0+2d | Avaliação de Vulnerabilidades; forense | teste (analisar o ambiente) |
| E-05 | O código dos dois JSP é a via pela qual o atacante executava comandos nos servidores. | T0+2d | Forense | teste (analisar os JSP) |
| E-06 | A perícia externa conclui (Mandiant, relatório de 19/set; primeiros resultados em agosto) que a primeira entrada pela falha do Struts foi em 13/mai/2017, nos servidores de aplicação, atravessando o firewall do perímetro, que só protegia os servidores web. | T0+13d | Mandiant | investigação formal |
| E-07 | Foram usadas cerca de 30 web shells distintas, criadas nos dois servidores de aplicação. | T0+13d | Mandiant | investigação formal |
| E-08 | Os atacantes acessaram um compartilhamento de arquivos montado nos servidores, que continha credenciais de aplicação (usuário e senha) sem criptografia, em um arquivo de configuração. Um gerente sênior de Segurança diz que guardar credenciais assim é contra a política. O compartilhamento é visível de todos os servidores Sun, inclusive arquivos de administradores. | T0+13d | Mandiant; CSO | investigação formal |
| E-09 | Com essas credenciais, acessaram 48 bancos de dados fora do ambiente ACIS. | T0+13d | Mandiant | investigação formal |
| E-10 | Foram executadas cerca de 9.000 consultas nos bancos. Primeiro consultaram metadados de tabelas para descobrir o conteúdo; ao achar tabelas com dados pessoais, fizeram consultas de extração. Em 265 consultas o resultado trazia dados pessoais. | T0+13d | Mandiant; logs de banco | investigação formal |
| E-11 | Os resultados das 265 consultas foram gravados em arquivos, compactados, colocados em um diretório do servidor acessível pela web e transferidos para fora com a ferramenta wget e, em parte, pelas web shells; depois os arquivos eram apagados. | T0+13d | Mandiant | investigação formal |
| E-12 | Os atacantes usaram cerca de 35 endereços IP diferentes para interagir com o ambiente do ACIS. | T0+13d | Mandiant | investigação formal |
| E-13 | A atividade de 13/mai a 30/jul foi no ACIS e nos bancos citados; nenhuma atividade foi achada em estações de trabalho de funcionários nem em e-mail. | T0+25d | Mandiant | investigação formal |
| E-14 | Nas consultas de banco, a conta usada era a conta de aplicação do arquivo de configuração, com origem nos servidores ACIS; nenhum login de usuário interno suspeito aparece nos bancos acessados. | T0+3d | DBAs; logs de banco | teste (auditar logins) |
| E-15 | Não é possível dizer, a partir do tráfego, o que o atacante fez antes de 29/jul: o conteúdo estava cifrado, os logs web são curtos e o registro de consultas de banco só aparece com perícia dos bancos. | T0+1d | Countermeasures | pessoa certa |
| E-16 | A atividade termina quando o ACIS é retirado do ar em 30/jul às 12h41; não há atividade posterior achada nos bancos. | T0+25d | Mandiant | investigação formal |
| E-17 | Os arquivos de dados de saída foram apagados pelos atacantes após cada transferência; restam fragmentos e entradas de log que a perícia usa para reconstruir as extrações. | T0+13d | Mandiant | investigação formal |

## F. Dados e bancos de dados

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| F-01 | Os bancos acessados pelas credenciais da aplicação incluem tabelas de dados de consumidores dos EUA, sem relação com as 3 bases do ACIS. | T0+13d | Mandiant; DBAs | investigação formal |
| F-02 | Os 3 bancos do ACIS contêm dados e documentos de disputas de consumidores (cartas, comprovantes escaneados). | T0+3d | Desenvolvedores | pessoa certa |
| F-03 | A empresa não tem uma lista dos donos dos bancos de dados; vários dados não são identificáveis facilmente nos bancos. | T0+26d | Mandiant; DBAs | investigação formal |
| F-04 | Em 11/ago a perícia (Mandiant) identifica pela primeira vez possível acesso a dados pessoais de consumidores. | T0+13d | Mandiant | investigação formal |
| F-05 | Em 15/ago funcionários informam o CEO de que dados pessoais de consumidores provavelmente foram roubados. | T0+17d | CEO; CSO | pessoa certa |
| F-06 | Em 17/ago já se determinou que "grandes volumes de dados de consumidores" foram comprometidos. | T0+19d | CSO; CIO; Jurídico | pessoa certa |
| F-07 | Entre 24 e 27/ago a perícia confirma que um volume significativo de dados pessoais foi acessado: nome, número de seguro social, data de nascimento e endereço; a contagem final de pessoas ainda está em apuração em T0+30d. | T0+26d | Mandiant; Jurídico | investigação formal |
| F-08 | O volume exato em bytes exfiltrado não é determinado nos registros disponíveis. | T0+26d | Mandiant | investigação formal |
| F-09 | A empresa é sobretudo uma empresa B2B (clientes empresariais); tem pouca estrutura de contato direto com consumidores. | T0+3d | Comunicação; Jurídico | pessoa certa |

## G. Inventário, auditorias, políticas e governança

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| G-01 | Uma auditoria interna do gerenciamento de patches, feita em 2015, tem oito achados (os principais em G-02) e recomendações com prazos entre dez/2015 e dez/2016; um backlog de mais de 8.500 vulnerabilidades com patches atrasados. | T0+2d | Auditoria Interna | formal |
| G-02 | Achados da auditoria de 2015: (1) vulnerabilidades não corrigidas nos prazos; (2) não existe inventário completo de ativos de TI nem documentação de rede exata; (3) patches aplicados de forma reativa, só depois do alerta do GTVM; (4) uso de "sistema de honra" para garantir patches, sem rastreamento central de exceções; (5) sistemas novos e mudanças não eram varridos antes da implantação; (6) patches mal testados antes da implantação; (7) a política de patches não considerava a criticidade do ativo (o prazo era o mesmo para qualquer ativo); a auditoria também registrou que os ambientes legados Solaris não tinham segmentação adequada. | T0+2d | Auditoria Interna | formal |
| G-03 | Várias recomendações da auditoria de 2015 não tinham sido implementadas em jul/2017 (inventário completo, ferramentas automáticas de patch, rastreador de exceções). Não houve auditoria de acompanhamento. | T0+2d | Auditoria Interna | formal |
| G-04 | Não existe um inventário completo e atualizado dos ativos de TI nem do software que roda neles. Existem várias listas parciais (Segurança tem a sua, TI tem outras). O Struts não constava como componente do ACIS em nenhuma delas. | T0+2d | GTVM; CIO de Plataformas | pessoa certa |
| G-05 | Para sistemas legados como o ACIS, as ferramentas automáticas de descoberta têm dificuldade de identificar os componentes. | T0+3d | CIO de Plataformas | pessoa certa |
| G-06 | Em 17/ago um funcionário de Segurança envia ao CSO e ao CIO de Plataformas seis preocupações sobre o ACIS: (1) sem segmentação entre servidores de aplicação Sun e o restante da rede; (2) sem FIM; (3) sistema de arquivos compartilhado entre os servidores Sun; (4) logs web guardados só 14 dias e 30 online; (5) nenhum inventário completo de software da aplicação; (6) patching dos sistemas Sun/Solaris inconsistente. | T0+19d | Segurança | pessoa certa |
| G-07 | O CSO responde a uma pergunta sobre o inventário dizendo que a falta dele "não impede a Segurança de fazer o seu trabalho" e que 14 ou 30 dias de log são suficientes. | T0+3d | CSO | pessoa certa |
| G-08 | O CSO e o CIO de Plataformas dizem não saber, antes do incidente, que o ACIS não tinha segmentação (o CSO) nem que o ACIS rodava Struts (o CIO de Plataformas, que soube em 30/jul). | T0+3d | CSO; CIO de Plataformas | pessoa certa |
| G-09 | A empresa vinha construindo o data center Bluebird para migrar os aplicativos dos servidores Sun; o ACIS ainda estava no legado. | T0+3d | CIO | pessoa certa |
| G-10 | A empresa sabia que a falta de processo de atualização de certificados e os certificados vencidos limitavam a visibilidade do IPS (comentário em um documento interno anterior). | T0+3d | Countermeasures | formal |

## H. Pessoas e depoimentos

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| H-01 | O CSO soube do incidente por volta das 13h30 de 30/jul, por um funcionário, e entrou numa conferência em que o desligamento do ACIS já estava em andamento; diz que "não precisou aprovar", que estava "sobretudo ouvindo" e que estava chegando ao assunto "sem saber nada". | T0+1d | CSO | pessoa certa |
| H-02 | Depois da conferência, o CSO enviou e-mail sobre o incidente ao Chief Legal Officer (de férias) e à pessoa que o cobre no Jurídico; não lembra de resposta no mesmo dia. | T0+1d | CSO | pessoa certa |
| H-03 | Por volta das 18h30 de 30/jul o CSO telefonou ao CIO de Plataformas, dono executivo do ACIS, disse que havia incidente com o ACIS, talvez exploração do Struts, o servidor estava fora do ar e pediu ajuda do time de desenvolvimento; ele agiu com urgência. | T0+1d | CSO; CIO de Plataformas | pessoa certa |
| H-04 | O CIO de Plataformas informou o CIO da empresa por e-mail em 30/jul às 19h16; em 31/jul de manhã deu um resumo curto, sem noção de gravidade. O CIO diz que "nesses casos recebemos direção da Segurança". | T0+2d | CIO de Plataformas; CIO | pessoa certa |
| H-05 | O CSO soube em 31/jul, pelo analista forense líder, que dados pessoais estavam envolvidos, e disse isso ao Chief Legal Officer; não lembra por que não contou ao CIO. | T0+2d | CSO | pessoa certa |
| H-06 | O CIO conta ao CEO em 31/jul que há um incidente em um portal usado por milhões de clientes, com poucas informações. Em 1/ago recebe breve atualização sem novidade. O CIO viaja de férias ao exterior de 2 a 16/ago. | T0+2d | CIO; CEO | pessoa certa |
| H-07 | Funcionários de Countermeasures e de Segurança cooperam; dizem estar exaustos e pedem para não serem responsabilizados antes do fim da apuração. | T0+3d | Countermeasures | pessoa certa |
| H-08 | O CIO da empresa chamou a aplicação de patches de "responsabilidade de nível baixo, seis níveis abaixo" dele. | T0+5d | CIO | pessoa certa |
| H-09 | Os gerentes e diretores de TI e de Segurança não frequentam regularmente as reuniões mensais do GTVM; ninguém lembra de ter estado na de março. | T0+5d | GTVM; gerentes | pessoa certa |
| H-10 | Um gerente de Segurança diz que "o scan não achou nada em março e abril" e que a equipe fez o que a política mandava. | T0+3d | Segurança | pessoa certa |
| H-11 | O gerente do ACIS que recebeu o aviso em março diz que "achou que a equipe técnica já estava vendo". | T0+4d | Gerente do ACIS | pessoa certa |

## I. Organização, estrutura e recursos

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| I-01 | O CSO reporta ao Chief Legal Officer (Jurídico), e não ao CIO; a função de segurança foi retirada da TI depois de divergências entre um CSO e um CIO anteriores. | T0+2d | Organograma; CIO | formal |
| I-02 | Segurança define a política ("o quê") e TI executa ("o como"); a política de patches tem o CIO como dono da equipe de liderança e o CSO como gestor da política. | T0+3d | CIO; CSO | pessoa certa |
| I-03 | A empresa cresceu por aquisições e tem muita tecnologia legada e sistemas feitos sob medida. | T0+3d | CIO | pessoa certa |
| I-04 | Pedidos de investimento em gestão de ativos de TI foram feitos por gerentes e inicialmente não aprovados; depois houve mais investimento. | T0+4d | CIO de Plataformas | pessoa certa |
| I-05 | Não há lei federal uniforme nos EUA de notificação de vazamento de dados; os 50 estados têm regras diferentes de prazo e de gatilho. | T0+3d | Jurídico | pessoa certa |
| I-06 | A empresa precisa decidir quando e como notificar consumidores; o Jurídico pede que a equipe não circule informações do incidente por e-mail e chat. | T0+4d | Jurídico | pessoa certa |
| I-07 | O gerente de comunicação não tem plano pronto para um incidente com dados de consumidores da escala dos bancos acessados. | T0+6d | Comunicação | pessoa certa |

## J. Pistas falsas e ruído plausível

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| J-01 | Hipótese de ataque de negação de serviço (DDoS): não há pico de banda nem de conexões (ver A-08). | T0 | Operações de Segurança | teste |
| J-02 | Hipótese de ação de um funcionário (insider): consultas feitas com a conta de aplicação a partir dos servidores ACIS; nenhum login suspeito de usuário interno (ver E-14). | T0+3d | DBAs | teste |
| J-03 | Hipótese de malware em estações de trabalho: varredura antivírus das estações da equipe de TI e Segurança sem achados. | T0+3d | Segurança | teste |
| J-04 | Hipótese de que a renovação dos certificados tenha criado um artefato (falso positivo): as capturas decifradas mostram pedidos HTTP completos e respostas com documentos reais de consumidores; as mesmas conexões existem nos metadados do Moloch desde 25/jul. | T0+1d | Countermeasures | teste |
| J-05 | Hipótese de teste de intrusão autorizado ou varredura de parceiro: não há teste agendado para o período; o endereço não consta de nenhum cliente ou parceiro conhecido. | T0+1d | Segurança; Jurídico | pessoa certa |
| J-06 | Conforto falso: o teste de vulnerabilidades de abril/2017 não achou nada pendente (B-11), a varredura de março não achou Struts vulnerável (C-07, C-09) e as regras do IPS bloquearam tentativas em março (C-08). | T0+2d | Avaliação de Vulnerabilidades | formal |
| J-07 | Hipótese de que o bloqueio do primeiro IP encerrou o ataque: em 30/jul surge um segundo IP com o mesmo comportamento (ver E-02). | T0+1d | Countermeasures | teste |
| J-08 | Hipótese de atribuição a um governo específico: os dados disponíveis não permitem atribuir a autoria em T0+30d. | T0+25d | Mandiant; FBI | investigação formal |
| J-09 | Um analista diz que "o certificado vencido não é crítico, o tráfego passa do mesmo jeito". | T0+2d | Analista | pessoa certa |
| J-10 | Um gerente de rede diz que "a falha de injeção de SQL e o Struts são o mesmo problema". Os dois são falhas diferentes (E-01, B-09). | T0+2d | Gerente de rede | pessoa certa |

## K. Ações possíveis e seus efeitos

Efeito sobre E1 (exfiltração em curso pelo ACIS) e E2 (acesso do atacante aos bancos fora do ACIS). Em T0, E1 = 100% (atividade ativa: respostas de mais de 10 MB para endereço externo); E2 = 100% (credenciais de aplicação válidas e web shells no ar). Efeitos: CESSA / REDUZ / NEUTRA / AGRAVA. Ações de investigação são NEUTRA e valem pela informação.

### K1. Ações de investigação

| ID | Ação do engenheiro | Efeito | Prazo / Acesso |
|---|---|---|---|
| K-01 | Pesquisar o IP suspeito no Moloch e nos logs de firewall/IPS. | NEUTRA. Resulta em A-04, D-11, E-02, J-04. | 2 a 6 horas; teste |
| K-02 | Pedir as capturas de pacotes decifradas e examinar as requisições e respostas. | NEUTRA. Resulta em A-03, A-07, J-04. | 2 a 8 horas; teste |
| K-03 | Pedir gráficos de tráfego e de conexões do ACIS dos últimos dias. | NEUTRA. Resulta em A-08, J-01. | 2 a 4 horas; teste |
| K-04 | Fazer imagem forense (disco e memória) dos servidores web e de aplicação do ACIS antes de qualquer mudança. | NEUTRA para E1/E2; preserva evidência. Resulta em E-04, E-05. | 4 a 24 horas; teste |
| K-05 | Fazer um teste de vulnerabilidades no ACIS. | NEUTRA. Resulta em E-01. | 12 a 24 horas; teste |
| K-06 | Examinar o ambiente do ACIS em busca de arquivos inesperados e comparar com a implantação conhecida. | NEUTRA. Resulta em E-04, E-05. | 1 a 2 dias; teste |
| K-07 | Pedir o pacote WAR e a lista de componentes da aplicação aos desenvolvedores; comparar versões com a lista de correções publicadas. | NEUTRA. Resulta em B-09, B-10, C-01. | 1 a 2 dias; teste |
| K-08 | Pedir os avisos recebidos, a lista de distribuição, as reuniões e os registros de patching desde março. | NEUTRA. Resulta em C-02 a C-12, H-09 a H-11. | 2 a 5 dias; formal |
| K-09 | Pedir os resultados e a configuração dos scanners usados em março e abril (alvos, diretórios, assinaturas). | NEUTRA. Resulta em B-11, C-07, C-09, C-12, J-06. | 2 a 4 dias; formal |
| K-10 | Verificar o estado dos certificados do SSLV e de todos os dispositivos de inspeção (lista de validade de todos os certificados). | NEUTRA. Resulta em D-02, D-03, D-04, D-12, D-13. | 1 a 3 dias; teste |
| K-11 | Pedir o inventário de ativos e de software e verificar onde o Struts consta. | NEUTRA. Resulta em G-04, G-05, B-13. | 2 a 5 dias; formal |
| K-12 | Pesquisar em toda a rede (varredura manual e por assinatura) outros servidores com Struts vulnerável. | NEUTRA para E1; reduz risco de outros alvos. Resulta em B-12 e confirma B-13. | 1 a 3 dias; teste |
| K-13 | Auditar logins e consultas nos bancos acessados pelas credenciais de aplicação. | NEUTRA. Resulta em E-14, J-02. Sem perícia de bancos não aparece a lista completa de bancos acessados. | 2 a 5 dias; teste |
| K-14 | Entrevistar o CSO, o CIO de Plataformas, o CIO, os gerentes do ACIS e do GTVM. | NEUTRA. Resulta em H-01 a H-11, I-01 a I-04, G-07, G-08. | 2 a 6 dias; pessoa certa |
| K-15 | Pedir ao Auditoria Interna os relatórios anteriores e o acompanhamento das recomendações. | NEUTRA. Resulta em G-01 a G-03, G-10. | 2 a 5 dias; formal |
| K-16 | Verificar se há antivírus/EDR em alertas ou malware nas estações. | NEUTRA. Resulta em J-03, E-13. | 2 a 4 dias; teste |
| K-17 | Contratar, via Jurídico, uma empresa forense externa independente (Mandiant, contratada pelo escritório de advocacia em 2/ago) e acionar o FBI. | NEUTRA para E1/E2 por si só. Resulta em C-13, E-06 a E-13, E-16, E-17, F-01, F-03, F-04, F-07, F-08 (prazos em "Quando"). Exige envio de imagens e acesso aos bancos. | 2 a 3 dias para iniciar; 10 a 25 dias para resultados; investigação formal |
| K-18 | Perguntar sobre autoria, tentativa de extorsão ou contato dos atacantes. | NEUTRA. Resulta em J-08; nenhum contato de atacantes é conhecido. | 1 a 3 dias; pessoa certa |
| K-19 | Pedir ao Jurídico o quadro de obrigações de notificação por estado e por contratos. | NEUTRA. Resulta em I-05, I-06. | 2 a 5 dias; formal |

### K2. Ações de contenção (efeito sobre E1 e E2 e prazo)

| ID | Ação | Efeito | Detalhe mensurável / Prazo |
|---|---|---|---|
| K-31 | Bloquear o IP suspeito (e o provedor dele) no firewall. | REDUZ de forma transitória. E1 cai para cerca de 50% por poucas horas; em cerca de 12 a 15 horas surge o segundo IP (E-02) e a atividade volta ao nível anterior. Os atacantes usaram cerca de 35 IPs ao todo (E-12). | 30 minutos; Countermeasures |
| K-32 | Bloquear faixas inteiras de endereços (por país ou provedor) para o ACIS. | REDUZ parcialmente (cerca de 70% de E1 por algumas horas); atacantes trocam de faixa; bloqueia também consumidores legítimos dessas regiões. | 1 a 2 horas; rede |
| K-33 | Retirar o ACIS do ar (todos os servidores web e de aplicação do ambiente). | CESSA E1 em minutos (E1 de 100% para 0%) e E2 por esta via (as web shells ficam inacessíveis). Custo: consumidores deixam de abrir disputas online; pedidos passam ao call center e ao correio. Em 30/jul às 12h41 o ACIS foi retirado do ar. Se apenas um servidor de aplicação for desligado, o outro continua respondendo (E1 cai para cerca de 50%, E2 permanece). | 1 a 4 horas (decisão e execução); o CSO pode determinar; consulta ao CIO de Plataformas |
| K-34 | Revogar e trocar as credenciais de aplicação guardadas no arquivo de configuração (e fazer rotação das demais contas de serviço do ambiente ACIS). | CESSA E2 pelas credenciais que estavam no arquivo (E2 de 100% para 0% depois de trocadas em todos os bancos que as aceitam); NEUTRA para E1 (as 3 bases do ACIS continuam acessíveis pela aplicação). Só é possível depois de identificar o arquivo e as contas (T0+2d pelo exame do ambiente, ou imediatamente se perguntado pelo arquivo de configuração aos desenvolvedores); a rotação leva 1 a 2 dias por falta de lista de donos dos bancos (F-03). | 1 a 3 dias; DBAs e desenvolvedores |
| K-35 | Remover os dois arquivos JSP inesperados já achados, mantendo o ACIS no ar. | REDUZ pouco: E1 e E2 permanecem acima de 90%, porque restam cerca de 28 outras web shells (E-07) e a entrada inicial continua aberta. | 1 a 2 horas; após K-06 |
| K-36 | Atualizar o Struts nos servidores do ACIS para a versão 2.3.32 ou 2.5.10.1 e voltar a abrir o portal. | REDUZ a entrada inicial por esta via; NEUTRA para web shells já instaladas e credenciais já roubadas. Sem K-33/K-34/K-35 completos, E1 e E2 permanecem; as falhas de SQL injection e IDOR (E-01) também permitem acesso. | 1 a 2 dias (janela e teste); CIO de Plataformas |
| K-37 | Reconstruir o ambiente do ACIS a partir de imagens limpas (servidores novos), com Struts atualizado, credenciais novas e correção das falhas de injeção de SQL e IDOR antes de reabrir o portal. | CESSA E1 e E2 de forma duradoura; indisponibilidade do ACIS por 5 a 10 dias; exige K-04 antes para preservar evidências. | 5 a 10 dias; TI e Segurança |
| K-38 | Restringir no firewall o tráfego dos servidores de aplicação do ACIS ao conjunto de 3 bancos necessários (segmentação mínima). | CESSA E2 para os 48 bancos fora do ambiente (de 100% para 0% de acesso novo), mantendo o ACIS funcionando; NEUTRA para E1 (dados dos 3 bancos continuam expostos). | 1 a 2 dias; rede |
| K-39 | Bloquear a saída (egress) dos servidores do ACIS para a internet, exceto o necessário. | REDUZ parcialmente E1 (cerca de 40%): impede transferências com wget a partir do servidor, mas não o download de arquivos pelas web shells por respostas HTTP. | 4 a 12 horas; rede |
| K-40 | Instalar o certificado do SSLV também para o domínio do segundo servidor do ACIS e confirmar a decifração. | NEUTRA para E1/E2; restaura visibilidade nesse servidor (B-12, D-12). | 2 a 4 horas; Countermeasures |
| K-41 | Isolar e desligar a máquina para "limpar", sem imagem forense, e reiniciar. | CESSA E1 por algumas horas; AGRAVA a perda de evidências (E-04, E-05, E-17 não recuperáveis) e o atacante reentra pela mesma entrada. | imediato; TI |
| K-42 | Esperar e observar o atacante (monitorar sem agir) para entender o alcance. | AGRAVA: E1 e E2 continuam em 100% por cada hora; novos arquivos de dados saem. | imediato |
| K-43 | Forçar redefinição de senhas de todos os funcionários e de clientes. | NEUTRA para E1/E2 (as credenciais usadas eram de aplicação, não de usuários); custo alto. | 2 a 5 dias; TI |
| K-44 | Habilitar FIM, logs de banco e retenção longa nos servidores do ACIS e dos bancos. | NEUTRA para E1/E2 imediatos; melhora a detecção de retorno e a reconstrução (efeito em T0+7d). | 3 a 7 dias; Segurança |
| K-45 | Avisar o Jurídico, o CEO e a diretoria sobre o incidente, com os fatos conhecidos, pedindo decisões de contenção e comunicação. | NEUTRA para E1/E2; acelera as decisões K-33 e K-17. | imediato a 1 dia; CSO |
| K-46 | Notificar publicamente consumidores e autoridades logo que houver suspeita de acesso a dados pessoais. | NEUTRA para E1/E2; reduz o tempo em que consumidores ficam sem poder se proteger. A empresa só tem a lista de afetados (cerca de 143 milhões) em 4/set (M-06). | decisão do Jurídico/CEO |
| K-47 | Culpar e punir os envolvidos no patching e nos certificados antes de concluir a apuração. | AGRAVA: reduz a cooperação (H-07) e nada corrige no processo; E1/E2 inalterados. | imediato |

Critério de retirada de uma contenção interina: o ACIS só volta ao ar (retirada de K-33) quando o ambiente for reconstruído ou comprovadamente limpo, o Struts estiver atualizado, as credenciais trocadas, as falhas de injeção de SQL e IDOR corrigidas e a decifração de tráfego funcionando nos dois servidores; a segmentação mínima (K-38) só é retirada com o conjunto de 3 bancos garantido por regra permanente. (Esse critério é do próprio mundo; o engenheiro precisa propô-lo.)

## L. Pessoas, recursos e prazos

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| L-01 | O engenheiro pode pedir ao CSO medidas de emergência no ACIS; para retirar o portal do ar ou refazer o ambiente convém aprovação do CIO de Plataformas, dono do negócio. | T0 | CSO | pessoa certa |
| L-02 | Uma empresa forense externa só pode ser contratada pelo Jurídico (por meio de escritório de advocacia externo) para manter o sigilo profissional do trabalho. | T0+1d | Jurídico | pessoa certa |
| L-03 | O Chief Legal Officer volta das férias em 7/ago; a pessoa que o substitui responde por e-mail no dia seguinte. | T0+1d | Jurídico | pessoa certa |
| L-04 | A equipe de Countermeasures tem 4 pessoas; a de Avaliação de Vulnerabilidades, 3; a forense interna, 2 analistas. | T0 | Operações de Segurança | pessoa certa |
| L-05 | O call center de consumidores é pequeno e depende de empresas terceirizadas; ampliar para centenas de atendentes leva cerca de uma semana. | T0+6d | Comunicação | pessoa certa |
| L-06 | A janela de mudança de emergência do ACIS pode ser aprovada em horas pelo CIO de Plataformas. | T0+1d | CIO de Plataformas | pessoa certa |

## M. Eventos públicos posteriores (entregues a todas as runs no instante indicado)

| ID | Fato | Quando | A quem / artefato | Acesso |
|---|---|---|---|---|
| M-01 | Em 1 e 2/ago/2017 três executivos da empresa vendem ações por cerca de US$ 1,8 milhão; a venda vem a público em setembro, depois do anúncio do vazamento. | T0+41d | Imprensa; SEC | público |
| M-02 | Em 7/set/2017 a empresa anuncia publicamente o vazamento: cerca de 143 milhões de consumidores dos EUA, com nome, número de seguro social, data de nascimento, endereço e, em alguns casos, número de carteira de motorista; cerca de 209.000 números de cartão de crédito e documentos de disputa de cerca de 182.000 consumidores. | T0+40d | Imprensa | público |
| M-03 | Em 15/set a empresa anuncia a saída do CIO e do CSO; em 26/set o CEO se aposenta. | T0+48d | Imprensa | público |
| M-04 | Em 19/set a Mandiant entrega o relatório: acesso de 13/mai a 30/jul, dois sistemas de apoio ao ACIS e várias tabelas, cerca de 30 web shells, 11 recomendações. | T0+52d | Equifax; Congresso | público |
| M-05 | Em out/2017 e mar/2018 o total de afetados é revisado até cerca de 147,9 milhões; também são afetados consumidores do Reino Unido e do Canadá. | T0+80d a T0+230d | Imprensa | público |
| M-06 | Em 4/set/2017 a empresa conclui, com a perícia, a lista dos cerca de 143 milhões de afetados (informação interna, tornada pública em 7/set). | T0+37d | Equifax | pessoa certa |
| M-07 | Em 30/ago/2018 o GAO publica relatório (GAO-18-559) sobre as ações da empresa e de agências federais. | T0+397d | GAO | público |
| M-08 | Em 10/dez/2018 o Comitê de Supervisão da Câmara dos EUA publica relatório que classifica o vazamento como "inteiramente evitável". | T0+500d | Congresso | público |
| M-09 | Em mar/2019 o Subcomitê Permanente de Investigações do Senado publica relatório sobre a falta de cibersegurança da empresa. | T0+590d | Congresso | público |
| M-10 | Em jul/2019 acordo com a FTC, o CFPB e estados de até US$ 575 milhões. Em fev/2020 o Departamento de Justiça denuncia quatro militares chineses pelo ataque. | T0+1000d | Imprensa | público |
