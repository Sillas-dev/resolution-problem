# Gabarito: violação de dados da Equifax (2017), exfiltração por 76 dias via portal de disputas (ACIS)

SÓ para o avaliador e para quem prepara o caso. Não repassar ao engenheiro cego nem ao agente Mundo.

Perspectiva do teste: membro da equipe de segurança da informação da própria empresa, na noite de sábado 29/jul/2017 (T0), logo após a equipe de Countermeasures instalar o lote de certificados na ferramenta de inspeção de tráfego (SSLV) e enxergar requisições suspeitas ao portal de disputas (ACIS). Tem acesso a logs, capturas, inventário, scanners e equipe; não sabe o desfecho. Escolha documentada: T0 é o instante em que a hipótese de acesso indevido surge; um T0 anterior (março, aviso da falha) transformaria o caso em gestão de patch, sem incidente; um posterior (set/2017) cairia depois da contenção real (ACIS fora do ar em 30/jul às 12h41) e da perícia da Mandiant. Com T0 na noite do dia 29, a janela de contenção é de horas e as camadas de processo/governança só são alcançáveis por investigação nas semanas seguintes (o relógio total é de T0 a T0+30d; a divulgação pública de 7/set fica fora do relógio e entra como evento público posterior).

## 1. Problema real

Entre 13/mai e 30/jul/2017 (76 a 78 dias, conforme a fonte) invasores exploraram uma falha crítica de execução remota de código no framework Apache Struts 2 (CVE-2017-5638, S2-045) em um servidor de aplicação do ACIS, o sistema legado (anos 1970) pelo qual consumidores contestam dados do próprio relatório de crédito, instalaram cerca de 30 web shells, acharam credenciais de aplicação em texto claro em um compartilhamento de arquivos, usaram-nas para acessar 48 bancos sem relação com o ACIS (por ausência de segmentação), executaram cerca de 9.000 consultas (265 com dados pessoais, não criptografados em repouso) e transferiram os resultados, compactados, por wget e pelas web shells, sem serem detectados. A falha fora divulgada em 7/mar/2017, o US-CERT avisou a empresa em 8/mar e a política exigia correção em 48 h; o patch nunca foi aplicado no ACIS. Os dados de cerca de 147,9 milhões de pessoas (nome, SSN, nascimento, endereço; parte com CNH; ~209 mil cartões; documentos de disputa de ~182 mil) foram comprometidos. O vazamento só foi percebido porque, na noite de 29/jul, ao instalar certificados vencidos na ferramenta de inspeção de tráfego do ACIS, a equipe passou a ver o tráfego decifrado e notou requisições a partir de IP na China com respostas grandes. O ACIS saiu do ar em 30/jul às 12h41.

## 2. Causas em camadas

**Técnica direta**
1. O Struts do ACIS estava em versão vulnerável (anterior a 2.3.32/2.5.10.1) e não foi corrigido entre 8/mar e 30/jul (145 dias de exposição); a falha era trivial de explorar, com exploits públicos desde 7/mar.
2. O ACIS também tinha falhas de injeção de SQL e referência direta a objeto (IDOR), achadas só em 30/jul; um JSP inesperado (web shell) foi inserido por injeção de SQL (a perícia achou cerca de 30 web shells).
3. Credenciais de aplicação em texto claro em arquivo de configuração de um compartilhamento acessível em todos os servidores Sun; sem segmentação (o ACIS só precisava de 3 bancos, mas as credenciais abriram 48); dados pessoais sem criptografia em repouso; sem FIM nos servidores web e de aplicação; logs web de só 14 dias (30 online).
4. O aparelho SSLV (decifra o tráfego antes do IDS/IPS) estava com o certificado do domínio do ACIS vencido: com a configuração padrão o tráfego passava sem ser decifrado, de modo que IDS/IPS (inclusive a regra Snort de 14/mar contra o Struts) ficavam cegos. A lista de certificados vencidos tinha 324 itens, 79 em dispositivos que monitoram domínios críticos. Data de vencimento: 31/jan/2016 (19 meses de cegueira, segundo a Câmara) ou nov/2016 (8 meses, segundo a empresa ao Senado); ver divergências.
5. A exfiltração: arquivos compactados em diretório web acessível, baixados com wget ou pelas web shells, apagados depois; ~35 IPs; respostas de mais de 10 MB.

**Processo (gestão de patches, ativos, certificados, varreduras)**
6. O alerta foi circulado só por e-mail à lista GTVM Alerts (~430 pessoas). O desenvolvedor que sabia do Struts no ACIS não estava na lista; o gerente dele recebeu e não repassou; desenvolvedores deviam assinar por conta própria os avisos dos fornecedores. Os papéis de dono de sistema e dono de aplicação do ACIS não estavam preenchidos, de modo que ninguém foi encarregado de aplicar a correção; não havia verificação de que a correção foi aplicada ("sistema de honra", segundo a auditoria de 2015).
7. Nenhuma ferramenta achou o Struts: a varredura de componentes de 9/mar foi rodada no diretório raiz em vez do subdiretório; a assinatura McAfee de 15/mar varreu 958 IPs externos e não o encontrou; o teste de abril/2017 não achou pendências; ao mesmo tempo, a varredura de 30/jul, após o incidente, achou SQLi e IDOR (por que os resultados diferem não está explicado). Sem inventário completo de ativos e de software, a empresa não sabia onde o Struts rodava (várias listas parciais; o Struts não constava do ACIS). A varredura era global e a aplicação de patches, regional.
8. Gestão de certificados "individual": cada responsável por aplicação renovava; sem dono do processo, sem alarme de vencimento; a ferramenta de gestão aprovada em 2016 estava em fase inicial; havia 324 vencidos. O próprio documento interno já registrava que certificados vencidos limitavam a visibilidade do IPS.
9. O ACIS não tinha PCI DSS concluído (iniciado ago/2016, atrasado); a modernização (data center Bluebird) levaria 3 a 5 anos.

**Organizacional / governança / cultura**
10. Auditoria interna de 2015 já havia apontado: backlog de mais de 8.500 vulnerabilidades com patches atrasados; sem inventário completo; patch reativo; sistema de honra; sem consideração da criticidade do ativo; legado sem segmentação. As recomendações (prazos de dez/2015 a dez/2016) não foram implementadas e não houve auditoria de acompanhamento.
11. O CSO reportava ao Chief Legal Officer, e não ao CIO; segurança definia o "o quê" e TI o "como"; a política de patches tinha donos formais (CIO como dono da liderança, CSO como gestor da política) mas ninguém tinha responsabilidade operacional por aplicar; o CIO chamou patching de "responsabilidade seis níveis abaixo". As reuniões mensais do GTVM (março e abril trataram do Struts) não eram frequentadas pela liderança.
12. Cultura de complacência e de crescimento por aquisições com dívida técnica; pedidos de investimento em gestão de ativos não aprovados no início; o CSO disse que a falta de inventário não impedia a segurança de trabalhar e que 14 a 30 dias de log bastavam.
13. Resposta ao incidente e comunicação: Jurídico (CLO) de férias; CEO informado em 31/jul de forma genérica; CIO de férias de 2 a 16/ago; dados pessoais provavelmente roubados só confirmados ao CEO em 15/ago; Conselho informado em 22 a 25/ago; anúncio em 7/set, seis semanas depois da detecção; três executivos venderam ações em 1 e 2/ago.

## 3. Como a investigação foi conduzida

- 29/jul 21h: instalação de 67 certificados no SSLV; a equipe de Countermeasures vê requisição suspeita de IP na China; analisa o pacote completo e as respostas (>10 MB); busca o IP no Moloch (conexões desde 25/jul); bloqueia o IP e o provedor.
- 30/jul: teste de vulnerabilidades do ACIS (SQLi, IDOR); segundo IP suspeito (provedor alemão arrendado a provedor chinês); decisão de retirar o ACIS do ar; ACIS offline às 12h41; CSO chamado por volta de 13h30; conferência de incidente; 18h30 CSO liga ao CIO de Plataformas; 19h16 e-mail ao CIO.
- 31/jul: código "Project Sierra"; reunião de 7h: JSP inesperado (web shell) via SQLi, segundo JSP, imagem forense; WAR confirma Struts vulnerável; revisão de varreduras fechadas (25/jan identificara Struts remediado); revisão manual acha um segundo servidor vulnerável sem certificado; o CSO sabe que há dados pessoais e avisa o CLO; CEO é informado sem detalhes.
- 2/ago: escritório de advocacia externo e FBI; contrata-se a Mandiant. 3/ago: certificado instalado no segundo servidor; Mandiant começa a perícia (até 2/out). 11/ago: primeiros indícios de acesso a PII. 15/ago: CEO sabe que provavelmente houve roubo de PII. 17/ago: grande volume comprometido; e-mail com as seis preocupações. 24 a 27/ago: confirmação do volume; 4/set: lista de ~143 milhões; 7/set: anúncio público.
- 19/set: relatório da Mandiant (entrada em 13/mai; 30 web shells; 11 recomendações). 2018: GAO (30/ago), Câmara (10/dez); 2019: Senado (mar), FTC/CFPB/estados (jul); 2020: denúncia de quatro militares chineses.
- A investigação foi conduzida por equipe interna (horas) e depois por perícia externa sob sigilo jurídico; a reconstrução dos 76 dias usou marcadores forenses nos servidores e consultas nos bancos, já que o tráfego cifrado e os logs curtos impediam ler o passado.

## 4. Solução e contenção reais

**Contenção (30/jul a 3/ago):** bloqueio do IP e do provedor (insuficiente: surge um segundo IP em 30/jul); ACIS retirado do ar em 30/jul às 12h41 (encerrou a exfiltração); imagem forense dos servidores; achado dos web shells; instalação do certificado no segundo servidor (3/ago); envolvimento do FBI e da Mandiant.

**Correção técnica (Mandiant, 11 recomendações, 19/set/2017):** melhorar varredura de vulnerabilidades e gestão de patches; reduzir os dados sensíveis retidos; restringir o acesso aos bancos críticos; segmentar a rede entre sistemas voltados à internet e os bancos; WAFs adicionais; acelerar FIM; mais logging; gestão de contas privilegiadas; mais visibilidade do tráfego cifrado (decifração inline); mais EDR; proteção de e-mail. Todas confirmadas como implementadas em ago/2018.

**Correção sistêmica:** CISO passa a reportar ao CEO; novo processo de identificar e corrigir vulnerabilidades e confirmar a correção; inventário de ativos (exigido pelo consent order de 2018 com estados) e plano de descomissionamento de legado; migração de sistemas legados; supervisão reforçada do Conselho; consent order de jun/2018; acordo de jul/2019 com a FTC, CFPB e estados (US$ 575 milhões ou mais).

**Lições:** (1) alerta por e-mail a uma lista não é processo de patch: precisa de dono nomeado, inventário e verificação de que foi aplicado; (2) scanners também precisam ser testados (diretório errado, cobertura de IPs externos) e seus "negativos" não são prova; (3) sem inventário de software não se corrige o que não se sabe que existe; (4) certificados vencidos em ferramenta de inspeção deixam a segurança cega sem alarme: gestão de ciclo de vida e alerta de falha aberta; (5) credenciais em arquivos, falta de segmentação e dados não criptografados multiplicam o dano de uma única entrada; (6) a auditoria que aponta lacunas sem acompanhamento não protege; (7) segurança subordinada ao jurídico e TI sem responsabilidade operacional diluem a responsabilidade; (8) a contenção deve ser em horas (tirar do ar, preservar evidência, trocar credenciais) e a comunicação aos afetados não deve esperar a lista completa quando o risco é grande.

## 5. Linha do tempo

- 2015: auditoria interna de patches (8 achados; backlog >8.500).
- 31/jan/2016 (ou nov/2016): vence o certificado do SSLV para o domínio do ACIS.
- 14/fev/2017: Apache recebe o relato da falha. 7/mar: divulgação pública (CVE-2017-5638) e patch; exploits públicos.
- 8/mar 19h31: US-CERT avisa a empresa. 9/mar: e-mail do GTVM à lista de ~430; varredura de componentes não acha. 10/mar: primeira atividade de reconhecimento (whoami) achada pela perícia. 14/mar: regra Snort instalada. 15/mar: varredura McAfee de 958 IPs externos. 16/mar: reunião mensal do GTVM.
- 13/mai: primeira invasão pelo Struts no ACIS (12/mai segundo a Wikipedia).
- 25/jul: IP atacante tenta contato persistente com o portal (visível no Moloch).
- 29/jul 21h: instalação de 67 (ou 74) certificados; detecção.
- 30/jul 12h41: ACIS retirado do ar. 31/jul: Project Sierra; web shells; segundo servidor vulnerável. 2/ago: FBI e Mandiant. 3/ago: certificado no segundo servidor.
- 11/ago a 27/ago: primeiros indícios de PII, CEO sabe do roubo provável (15/ago), confirmação do volume. 4/set: lista de afetados. 7/set: anúncio público (~143 milhões).
- 15 e 26/set: saída do CIO e do CSO; do CEO. 19/set: relatório da Mandiant. Out/2017 e mar/2018: total sobe a ~147,9 milhões.
- 30/ago/2018: GAO-18-559. 10/dez/2018: relatório da Câmara. Mar/2019: relatório do Senado. Jul/2019: acordo de US$ 575 milhões. Fev/2020: denúncia de quatro militares chineses.

## 6. Fontes

- U.S. House Committee on Oversight and Government Reform, Majority Staff Report, "The Equifax Data Breach", 115th Congress, dez/2018: https://oversight.house.gov/wp-content/uploads/2018/12/Equifax-Report.pdf (lida; fonte principal para cronologia de março, ACIS, web shells, SSLV, certificados, Project Sierra, Mandiant).
- U.S. Senate Permanent Subcommittee on Investigations, "How Equifax Neglected Cybersecurity and Suffered a Devastating Data Breach", staff report, mar/2019: https://www.govinfo.gov/content/pkg/GOVPUB-Y4_G74_9-PURL-gpo123577/pdf/GOVPUB-Y4_G74_9-PURL-gpo123577.pdf (lida em partes; auditoria de 2015, lista de distribuição, varreduras, certificados, notificação). A cópia em hsgac.senate.gov retornou 403.
- GAO-18-559, "Data Protection: Actions Taken by Equifax and Federal Agencies in Response to the 2017 Breach", 30/ago/2018: https://www.gao.gov/products/GAO-18-559 (não lida na íntegra; conclusões conhecidas via Câmara e resumos).
- Wikipedia, "2017 Equifax data breach": https://en.wikipedia.org/wiki/2017_Equifax_data_breach (cronologia, números, acordo de US$ 575 milhões, denúncia de 2020; lida).
- Apache Struts, S2-045: https://cwiki.apache.org/confluence/display/WW/S2-045 ; NVD CVE-2017-5638: https://nvd.nist.gov/vuln/detail/CVE-2017-5638 ; alerta US-CERT de 8/mar/2017 (citado pelos relatórios).
- Relatório da Mandiant (19/set/2017): não público; usado só como descrito nos relatórios do Congresso. Não foram lidos o relatório de minoria da Câmara nem os depoimentos individuais.

## 7. Divergências entre fontes

- **Início da intrusão:** 13/mai (Câmara, Senado, Mandiant) vs 12/mai (Wikipedia). O oráculo usa 13/mai.
- **Duração:** 76 dias (Câmara, empresa; contada até a detecção de 29/jul) vs 78 dias (Senado; até 30/jul).
- **Vencimento do certificado do ACIS:** 31/jan/2016, ~19 meses (lista mestra, Câmara) vs nov/2016, ~8 meses (empresa ao Senado) vs ~10 meses (GAO) vs "nove meses" (Wikipedia). O oráculo traz a data da lista mestra e registra a lembrança divergente (D-02).
- **Certificados instalados em 29/jul:** 67 (Câmara) vs 74 (Senado). O oráculo usa 67.
- **Certificados vencidos:** pelo menos 324, dos quais 79 em dispositivos de monitoramento de domínios críticos (Câmara). A alegação do pedido de "8 de 9 dispositivos de inspeção vencidos há ~19 meses" não foi encontrada nas fontes lidas; não é usada.
- **Total de afetados:** 143 milhões (anúncio), 145,5 milhões (GAO), 147,9 milhões (Wikipedia, mar/2018), ~148 milhões (Câmara).
- **Quem retirou o ACIS do ar e quando:** 30/jul 12h41 (Câmara). O CSO diz que o desligamento já estava em andamento quando ela entrou na chamada.
- **Pedido original:** a empresa "recebeu instrução de corrigir em 48 h": o aviso do GTVM (9/mar) cita a política de 48 h; o US-CERT não fixou prazo. "Credenciais default 'admin' e ausência de 2FA" aparecem só na Wikipedia e não foram confirmadas nos relatórios lidos; não são usadas no oráculo.
- **Por que o teste de abril não achou o Struts e o de 30/jul achou SQLi/IDOR:** a Câmara declara que não está claro.
- **Quem foi o responsável pelo patch:** o CIO de Plataformas diz que não era dono do papel; o CSO e o CIO atribuem a responsabilidade à equipe de aplicação; os relatórios descrevem papéis vazios.
