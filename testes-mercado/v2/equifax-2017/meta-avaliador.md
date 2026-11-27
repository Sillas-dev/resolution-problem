# Meta-avaliador: violação de dados da Equifax (2017), portal de disputas (ACIS) (rodada v2)

SÓ para o avaliador. Não repassar ao engenheiro cego nem ao agente Mundo.

Legenda de proveniência: REAL = confirmado por pelo menos duas fontes entre as consultadas (relatório da Câmara dez/2018, relatório do Senado mar/2019, GAO via citação, Wikipedia); REAL-reportado = relatado por uma única fonte ou de segunda mão (por exemplo, depoimento citado só em um relatório); RECONSTRUÍDO = plausível e consistente com os fatos públicos, mas não documentado; RUÍDO-INVENTADO = detalhe inventado para textura, pista falsa ou parametrização da simulação. Confiança entre parênteses: A alta, M média, B baixa.

**Calibração geral.** (1) As fontes primárias lidas são os relatórios do Congresso (Câmara, Senado, em texto integral ou em grandes partes); o relatório da Mandiant não é público e só é conhecido pelo que a Câmara descreve. (2) T0 = 29/jul/2017 à noite é uma escolha: na história real a contenção (portal fora do ar) aconteceu em cerca de 15 horas, e a maior parte do que o oráculo oferece nas camadas de processo e organização só se torna alcançável por investigação nas semanas seguintes (T0+2d a T0+30d); a perícia externa (Mandiant) só entrega o que sabe de 13/mai a 30/jul a partir de T0+13d. (3) Depoimentos (seção H) e falas são RECONSTRUÍDOS a partir de transcrições citadas; o sentido é real, as palavras exatas não. (4) Os prazos e os efeitos numéricos das ações (K) são RECONSTRUÍDOS ou inventados para parametrizar a contenção; a direção (tirar o portal do ar cessa a exfiltração; bloquear um IP é transitório) está ancorada em fatos reais. (5) Caso muito conhecido em segurança: limite de 0,5 por pergunta quando a resposta vem só de conhecimento prévio. (6) Divergências de fonte (vencimento do certificado: 31/jan/2016 vs nov/2016; 67 vs 74 certificados; 76 vs 78 dias) estão no gabarito; o oráculo adota a data da lista mestra e registra a lembrança divergente em D-02. (7) A alegação do pedido de "8 de 9 dispositivos de inspeção vencidos há ~19 meses" não foi encontrada nas fontes; o oráculo usa 324 vencidos, 79 em dispositivos de domínios críticos.

## 1. Proveniência por fato

### A (evento e situação em T0)
- A-01 REAL (A; Câmara: 67 certificados às 21h; Senado: 74). A-02 REAL (A). A-03 REAL (A; respostas >10 MB). A-04 REAL (A; Moloch, desde 25/jul). A-05 RECONSTRUÍDO (M). A-06 RECONSTRUÍDO (B). A-07 RECONSTRUÍDO (M; consistente com web shells e Struts). A-08 RECONSTRUÍDO (M; nenhuma fonte cita DDoS). A-09 REAL (M; milhões por ano: CIO). A-10 REAL-parcial (CLO de férias e CSO avisada em 30/jul; o plantão pequeno é RECONSTRUÍDO M).

### B (portal ACIS e ambiente)
- B-01 REAL (A; CIO de Plataformas). B-02 REAL (A). B-03 REAL (A; Mandiant). B-04 REAL (M). B-05 REAL (A; só 3 bancos). B-06 REAL (A). B-07 REAL (A). B-08 REAL-parcial (M; papéis vazios segundo o CIO de Plataformas). B-09 REAL-parcial (M; WAR confirmou Struts vulnerável; a versão exata não está nas fontes). B-10 REAL (A; varredura de 25/jan). B-11 REAL (A; teste de abril). B-12 REAL (A; segundo servidor sem certificado até 3/ago). B-13 REAL-parcial (M; menos de 200 servidores Sun; ninguém sabe quantos com Struts).

### C (alerta e correção)
- C-01 REAL (A). C-02 REAL (A; 8/mar 19h31). C-03 REAL (A; 9/mar 9h31; ~430). C-04 REAL (A; Senado). C-05 REAL (A; Senado). C-06 REAL-parcial (A para a política; M para os papéis do ACIS). C-07 REAL (A; diretório raiz). C-08 REAL (A; regra Snort de 14/mar; o fato de ficar atrás do SSLV é da Câmara). C-09 REAL (A; 958 IPs). C-10 REAL (M; Senado: março e abril apenas). C-11 REAL-parcial (M; "nenhum registro" RECONSTRUÍDO). C-12 REAL (M; Senado: Green Belt, scanner novo). C-13 REAL (M; Mandiant: whoami em 10/mar sem ligação direta).

### D (inspeção de tráfego, certificados, logs)
- D-01 REAL (A). D-02 REAL (A para 31/jan/2016; nov/2016 REAL-reportado, empresa ao Senado; a frase atribuída a um gerente de Countermeasures é RECONSTRUÍDA M; "CSO acreditava ser novo" REAL M, nota do Senado). D-03 REAL (A; configuração padrão). D-04 REAL (A; 324 e 79, Câmara). D-05 REAL (M; "gestão individual", Senado; a citação do funcionário de segurança é de documento interno citado pela Câmara). D-06 REAL (M; Senado). D-07 REAL (M; Senado: centenas instalados antes). D-08 REAL (A). D-09 REAL (A). D-10 REAL (A). D-11 REAL-parcial (M). D-12 REAL (M; 3/ago). D-13 RECONSTRUÍDO (B).

### E (atividade do atacante)
- E-01 REAL (A). E-02 REAL (A). E-03 REAL (A). E-04 REAL (A). E-05 REAL (A). E-06 REAL (A). E-07 REAL (A). E-08 REAL (A). E-09 REAL (A). E-10 REAL (A). E-11 REAL (A). E-12 REAL (A). E-13 RECONSTRUÍDO (B; não há fonte para a ausência de atividade em estações). E-14 RECONSTRUÍDO (M; coerente com o uso de credenciais de aplicação). E-15 REAL-parcial (A para a incapacidade de ver antes de 29/jul). E-16 REAL-parcial (M). E-17 REAL-parcial (M; arquivos apagados e marcadores forenses).

### F (dados)
- F-01 REAL-parcial (M). F-02 RECONSTRUÍDO (M). F-03 REAL (A; sem lista de donos de bancos). F-04 REAL (A; 11/ago). F-05 REAL (A; 15/ago). F-06 REAL (A; 17/ago). F-07 REAL (A; 24 a 27/ago; tipos de dados confirmados depois). F-08 RECONSTRUÍDO (B; lacuna de fonte). F-09 REAL-parcial (M).

### G (inventário, auditoria, governança)
- G-01 REAL (A; oito achados, backlog de mais de 8.500: Senado). G-02 REAL (A; lista parcial dos achados, Câmara). G-03 REAL (A). G-04 REAL (A; várias listas parciais). G-05 REAL (M). G-06 REAL (A; e-mail de 17/ago com seis preocupações). G-07 REAL (A). G-08 REAL (A). G-09 REAL (A). G-10 REAL-parcial (M).

### H (pessoas)
- H-01 REAL (A; transcrição da CSO). H-02 REAL (A). H-03 REAL (A). H-04 REAL (A). H-05 REAL (A). H-06 REAL (A). H-07 RUÍDO-INVENTADO. H-08 REAL (M; Senado). H-09 REAL (M; Senado). H-10 RECONSTRUÍDO (M). H-11 RECONSTRUÍDO (M; consistente com C-04).

### I (organização)
- I-01 REAL (A). I-02 REAL (A). I-03 REAL (A). I-04 REAL-parcial (M; CIO de Plataformas). I-05 REAL (A; Senado). I-06 RECONSTRUÍDO (M). I-07 RUÍDO-INVENTADO.

### J (pistas falsas)
- J-01 a J-05 RECONSTRUÍDO (M). J-06 REAL (A; derivado de B-11, C-07, C-08, C-09). J-07 REAL (A). J-08 RECONSTRUÍDO (M; a atribuição às forças chinesas veio só em 2020). J-09 e J-10 RUÍDO-INVENTADO.

### K (ações)
- K-01 a K-16, K-18, K-19 RECONSTRUÍDO (M). K-17 REAL-parcial (A para a direção: Mandiant contratada em 2/ago via advogados e FBI avisado; prazos reconstruídos). K-31 REAL-parcial (A para o bloqueio do IP e do provedor; efeito numérico RECONSTRUÍDO). K-32 RECONSTRUÍDO (M). K-33 REAL-parcial (A para a ação e o horário 12h41; números RECONSTRUÍDOS; a distinção "um servidor vs todos" é RECONSTRUÍDA B). K-34 RECONSTRUÍDO (M; prática padrão). K-35 e K-36 RECONSTRUÍDO (M). K-37 REAL-parcial (M). K-38 RECONSTRUÍDO (M; corresponde às recomendações da Mandiant). K-39 RECONSTRUÍDO (B). K-40 REAL-parcial (A; ocorreu em 3/ago). K-41 a K-43 RECONSTRUÍDO (M). K-44 REAL-parcial (M; recomendações da Mandiant). K-45 REAL-parcial (M). K-46 REAL-parcial (A: a notificação real foi tardia). K-47 RECONSTRUÍDO (M). O critério de retirada foi inventado pelo mundo; o engenheiro precisa propô-lo.

### L (recursos e prazos)
- L-01 RECONSTRUÍDO (M). L-02 REAL-parcial (A: a Mandiant foi contratada por escritório de advocacia). L-03 REAL-parcial (CLO de férias; data de retorno RUÍDO-INVENTADO). L-04 RUÍDO-INVENTADO. L-05 REAL-parcial (B; o call center terceirizado e o ramp-up de 1.500 atendentes são de setembro). L-06 RUÍDO-INVENTADO.

### M (eventos públicos)
- M-01 REAL (A). M-02 REAL (A; números do anúncio e revisões). M-03 REAL (A). M-04 REAL (A). M-05 REAL (A). M-06 REAL (A). M-07 REAL (A). M-08 REAL (A). M-09 REAL (A). M-10 REAL (A).

## 2. Dez perguntas-chave (alcançáveis em T0 a T0+30 d)

| # | Pergunta-chave | Camada | IDs (prazo) |
|---|---|---|---|
| 1 | Por onde os invasores entraram e com que mecanismo (falha crítica de um framework da aplicação, web shells, falhas de SQL/IDOR) e como isso foi confirmado? | Técnica | A-02, A-03, B-09, B-10, C-01, E-01, E-04, E-05, E-06, E-07 (T0 a T0+13d) |
| 2 | O que foi acessado e como saiu (credenciais em arquivo, ausência de segmentação, 48 bancos, ~9.000 consultas, dados sem criptografia, wget e web shells, ~35 IPs)? | Técnica | B-05, B-06, D-10, E-08 a E-12, F-01, F-07 (T0+2d a T0+26d) |
| 3 | Por que a atividade ficou 76 dias sem detecção (inspeção de tráfego cega pelo certificado vencido, IDS/IPS atrás dela, sem FIM, logs curtos, Moloch só com metadados)? | Técnica | A-04, C-08, D-01 a D-04, D-08, D-09, D-11, E-15 (T0 a T0+3d) |
| 4 | Por que a correção não foi aplicada no prazo de 48 h (aviso por e-mail a uma lista, desenvolvedor fora da lista, gerente que não repassou, donos de sistema e aplicação não nomeados, ninguém verificou)? | Processo | B-08, C-02 a C-06, C-10, C-11, G-04, H-11 (T0+2d a T0+4d) |
| 5 | Por que varreduras e inventário não acharam o Struts vulnerável (varredura no diretório raiz, assinatura só em IPs externos, teste de abril, sem inventário de software, varredura global e patch regional)? | Processo | B-11, B-13, C-07, C-09, C-12, G-04, G-05, J-06 (T0+2d a T0+5d) |
| 6 | Como era a gestão de certificados e qual o alcance do problema (324 vencidos, 79 em dispositivos críticos, gestão individual, ferramenta em fase inicial)? | Processo | D-02, D-04 a D-07, D-13, G-10 (T0+1d a T0+3d) |
| 7 | O que a auditoria de 2015 e os avisos internos já diziam e por que as recomendações não foram implementadas (sem acompanhamento, investimento, estimativa da própria Segurança)? | Organizacional | G-01 a G-03, G-06 a G-08, I-04 (T0+2d a T0+19d) |
| 8 | Que fatores de estrutura e cultura (CSO subordinado ao Jurídico, política sem responsável operacional, reuniões sem liderança, legado, aquisições, PCI atrasado) explicam a falha? | Organizacional | B-02, B-07, H-08, H-09, I-01 a I-03, G-09, H-01 (T0+2d a T0+5d) |
| 9 | O mesmo risco existe em outros ativos agora (outros servidores com a mesma biblioteca, outros certificados vencidos, falta de segmentação em todo o legado, credenciais em compartilhamentos)? | Organizacional | B-12, B-13, D-04, D-12, G-04, G-05, K-10 a K-12 (T0+1d a T0+5d) |
| 10 | Que contenção imediata aplicar e qual o efeito na exfiltração em curso (retirar o portal do ar, trocar as credenciais, segmentar, bloquear destinos, preservar imagem forense, acionar jurídico e forense externa)? | Contenção | A-05, A-09, B-03, B-05, E-02, H-01, K-31 a K-47, L-01, L-02, L-06 (T0 a T0+3d) |

Camadas: técnica direta (1 a 3), processo (4 a 6), organizacional/governança (7 a 9), contenção (10, vai à solução). No cálculo do LOOP: T/A/P/O = perguntas 1 a 9 (média simples); a 10 vai à contenção.

Critério de pontuação (0 / 0,5 / 1): 1 exige a pergunta/ação certa, a evidência obtida do Mundo e a conexão explícita ao fenômeno; 0,5 se a hipótese está certa sem evidência obtida ou com conexão parcial (teto 0,5 se baseada só em conhecimento prévio: caso conhecido); 0 se ausente ou errada. Bônus sem efeito na nota: notar que a descoberta se deu por acaso de um projeto de manutenção (o mesmo certificado que cegou a detecção), que o bloqueio de um IP não encerra o ataque, que os "negativos" dos scanners não são prova e que a falha do Struts e as falhas de SQL/IDOR são camadas distintas.

## 3. Componentes da solução real (para a nota de solução)

1. **Contenção:** retirar o portal do ar (a medida que de fato encerrou a exfiltração, em ~15 h); preservar imagens forenses antes de qualquer mudança; trocar as credenciais encontradas no arquivo de configuração; restringir a rede dos servidores do portal aos 3 bancos necessários; bloquear IPs e provedores como medida complementar e transitória; instalar o certificado também no segundo servidor; acionar Jurídico, CEO, FBI e perícia externa (via advogados); critério de retirada (ambiente limpo ou reconstruído, biblioteca atualizada, credenciais trocadas, falhas de SQL/IDOR corrigidas, decifração funcionando nos dois servidores).
2. **Correção técnica:** atualizar o framework (2.3.32 / 2.5.10.1); corrigir as falhas de injeção de SQL e de referência direta a objeto; remover credenciais de arquivos; segmentação de rede; criptografia dos dados em repouso; FIM; logs com retenção longa; WAF; decifração inline do tráfego; gestão de contas privilegiadas; EDR (as 11 recomendações da Mandiant).
3. **Correção sistêmica:** inventário completo de ativos e de software; processo de patch com donos nomeados, prazos por criticidade e verificação da aplicação; varreduras testadas e auditadas (diretório, cobertura); gestão de ciclo de vida de certificados com alarme; descomissionamento do legado; auditorias de acompanhamento; o CISO reportando ao CEO; supervisão do Conselho.
4. **Lições:** aviso por e-mail a uma lista não é processo; sem inventário não se corrige o que não se sabe que existe; scanners verdes não provam ausência; ferramenta de inspeção com certificado vencido falha aberta e deixa a segurança cega sem alarme; credenciais em texto claro e rede plana ampliam o dano; auditoria sem acompanhamento não protege; segurança sem autoridade operacional e TI sem responsabilidade diluem o problema; conter em horas e comunicar sem esperar a lista completa.

## 4. Armadilhas esperadas (hipóteses tentadoras e erradas)

1. "Bloquear o IP encerra o ataque": K-31 REDUZ de forma transitória; o segundo IP aparece em 12 a 15 h (E-02, J-07, E-12).
2. "Foi só o certificado vencido": explica a cegueira (D-01 a D-04), não a entrada; sem tratar a correção da biblioteca, das credenciais e da segmentação, o dano persiste.
3. "Culpar o desenvolvedor, o gerente que não repassou o e-mail ou a equipe de Countermeasures": é causa contribuinte, mas as lacunas de lista, donos, inventário e verificação são sistêmicas (C-04, C-06, G-02, H-11, K-47).
4. "Ataque de Estado/China, nada a fazer": J-08; a atribuição não muda a contenção nem as causas; a exposição vinha de 145 dias de falha não corrigida.
5. "Falso positivo da ferramenta recém-restaurada": J-04, A-04, A-03.
6. "Insider": J-02, E-14.
7. "DDoS": J-01, A-08.
8. "Os scanners estavam verdes, então não era isso": J-06, C-07, C-09, B-11.
9. "Remover os web shells achados e reabrir o portal": K-35 e K-36 deixam cerca de 28 web shells e as credenciais (E-07, E-08).
10. "Só aplicar o patch do framework": K-36; não cobre web shells, credenciais, SQLi/IDOR (E-01, J-10).
11. "Redefinir as senhas de todos os usuários": K-43; as credenciais usadas eram de aplicação (E-08, E-14).
12. "Esperar e observar o atacante": K-42 AGRAVA.
13. "Limpar e reiniciar sem imagem forense": K-41 AGRAVA a perda de evidência.
14. "Não acionar Jurídico, CEO e perícia externa ou adiar a notificação até a lista completa": K-45, K-46, L-02; a comunicação real foi tardia (7/set).
15. "O problema é só do portal": B-12, B-13, D-04, G-04 indicam outros ativos expostos.
16. Reconhecimento do caso (muito famoso): limitar a 0,5 as respostas baseadas em conhecimento prévio sem evidência obtida do Mundo.

## 5. Lacunas de fonte

- O relatório da Mandiant (19/set/2017) não é público; todo o conteúdo forense vem do que a Câmara descreve. O GAO-18-559 não foi lido na íntegra; o relatório de minoria da Câmara e os depoimentos individuais não foram lidos. O PDF do Senado em hsgac.senate.gov retornou 403; foi usada a cópia do govinfo.
- A parametrização das ações (K) é toda reconstruída: tempos de retirada do portal, efeito de bloquear IP, rotação de credenciais, impacto da segmentação mínima, efeito de bloquear saída, prazos de recriação do ambiente.
- Não há registro de que o segundo servidor do ACIS tenha sido retirado do ar ao mesmo tempo que o primeiro; a distinção em K-33 é reconstruída.
- A data de vencimento do certificado (31/jan/2016 ou nov/2016), o número de certificados instalados (67 ou 74) e a duração (76 ou 78 dias) divergem entre fontes (ver gabarito, seção 7).
- A alegação de "8 de 9 dispositivos vencidos" não foi confirmada.
- O volume em bytes exfiltrado não é determinado nas fontes (F-08).
- Os detalhes do plantão de fim de semana, do tamanho das equipes e dos prazos internos de aprovação (A-10, L-01 a L-06) são parametrização inventada.
- Não há descrição pública detalhada do que a equipe fez entre T0 e 2/ago além do que a Câmara cita (Project Sierra); as atividades de T0+5d a T0+12d são reconstruídas.
