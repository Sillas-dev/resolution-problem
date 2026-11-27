# Gabarito — Therac-25 (1985–1987)

Uso exclusivo do avaliador. Caso-base do briefing: primeiro acidente de Tyler (East Texas Cancer Center, 21/03/1986, sexta-feira), visto pelo físico médico do hospital (papel de Fritz Hager).

## 1. O que realmente aconteceu (resumo)

Acelerador linear de dupla função (elétrons e raios-X) da AECL (Canadá). Em certas sequências de edição rápida dos parâmetros no console, o software deixava o hardware num estado inconsistente: feixe ajustado para modo raios-X (corrente muito maior que a de elétrons; fator ~100x é conhecimento geral da literatura, não verificado nas fontes lidas) com a mesa giratória (turntable) na posição de elétrons, sem o espalhamento adequado. O paciente recebeu feixe de alta energia concentrado, não espalhado. As câmaras de ionização saturavam, então o console mostrava dose baixa e a máquina indicava "subdose". Operadores pressionavam P para prosseguir e o paciente recebia nova rajada. Seis acidentes com sobredoses massivas (1985–1987), ao menos 3 mortes diretamente atribuídas (a literatura varia: 3 a 4; ver divergências).

## 2. Causas em camadas

### 2.1 Física / técnica direta
- **Corrida de dados (race condition) na entrada de dados (Tyler):** a tarefa de tratamento (Treat) roda por fases (Tphase). O flag de "entrada de dados completa" é ativado quando o cursor chega à linha de comando, mas não garante que as edições terminaram. Edições de modo/energia feitas depois desse flag (dentro da janela em que os ímãs de curvatura são ajustados, cerca de 8 s) não eram relidas pela rotina de verificação (Ptime só checava edições enquanto o flag dos ímãs estava ligado e o limpava na primeira passagem). Resultado: variável de energia/modo (MEOS) e posição do colimador/turntable (tarefa Hand) dessincronizadas, sem nenhuma checagem de consistência.
- A tela mostrava o modo corrigido ("e") e "beam ready", mas o hardware ficou em X-ray (alta corrente) com turntable em posição de elétrons: feixe não espalhado, dose estimada 16.500–25.000 rads em <1 s em ~1 cm (prescrito: 180 rads).
- Disparo só era reproduzível com digitação rápida (operadora experiente; sequência x → seta ↑ → e → Return várias vezes → B em poucos segundos). Operadores novos/lentos não disparavam.
- **Saturação de câmaras de ionização:** sob densidade de ionização muito alta do feixe não espalhado, a leitura do monitor de dose ficava baixa (6 UM contra 202 prescritas). O sistema "mentia" por design: indicava subdose, e o operador "continuava" (P).
- **Contador de 8 bits (Yakima 1987, outro defeito independente):** a rotina Set-Up Test incrementava o byte Class3 a cada passagem; a cada 256ª passagem ele valia zero e a rotina Lmtchk pulava a checagem do colimador superior (Chkcol). Se "set" fosse pressionado nesse instante, disparava o feixe de 25 MeV sem alvo/espalhamento. Correção: Class3 passa a receber valor fixo diferente de zero (em vez de incremento). Este defeito já estava presente nos acidentes anteriores.
- **Hamilton (1985):** parada "H-tilt" / "no dose" após 5 s; operador apertou P cinco vezes. AECL atribuiu a falha a microswitches do turntable, sem reproduzir; Leveson considera erro de software mais provável e a causa exata nunca foi confirmada. Retries de P (5) permitiram a repetição da sobredose.

### 2.2 Arquitetural
- **Remoção de intertravamentos de hardware** do Therac-20/anteriores; segurança delegada ao software (ponto único de falha). No Therac-20 os mesmos defeitos de software existiam mas eram mascarados pelos disjuntores/fusíveis de hardware (um físico, Frank Borger, achou um bug equivalente no Therac-20 via fusíveis queimados).
- **Reuso de código legado** (Therac-6/20) sem reanálise de suposições; código principalmente escrito e testado por um único programador, em assembly, sem testes unitários significativos (testes só do sistema integrado, ~2.700 h).
- **Sem independência de verificação:** sem checagem cruzada de modo/energia/posição; sem monitor independente de dose por pulso; sem trilha de auditoria/registro de eventos; software sem autoverificações defensivas.
- **Mensagens de erro crípticas:** "MALFUNCTION N" (1 a 64) sem texto; folha na lateral ("54 = dose input 2"); manual não explicava; mais de uma dezena de pausas por dia (até ~40) treinaram operadores a ignorá-las; "TREATMENT PAUSE" permitia P para continuar (até 5 vezes; depois da pressão canadense reduzido a 3).
- **Interface "amigável" × segurança:** edição por setas na tela, retrabalho rápido, sem bloqueio durante a configuração dos ímãs.

### 2.3 Processo / organizacional / regulatória
- **Análise de risco inadequada:** fault tree de março/1983 só tratava hardware; atribuiu probabilidades sem fundamento (10^-11 para "computador seleciona energia errada"; 4x10^-9 para modo errado). Depois do Hamilton, AECL afirmou melhora de "cinco ordens de grandeza" sem base.
- **Negação do fabricante:** respostas a Kennestone (físico foi ameaçado com acusação de difamação), Yakima (carta de 24/fev/1986: "não poderia ter sido produzida por qualquer mau funcionamento"), Tyler ("sobredose impossível"; sugerida causa elétrica).
- **Sem canal de aprendizagem entre usuários:** cada hospital via um caso isolado; hospitais não eram obrigados a reportar à FDA (só fabricantes/importadores); AECL só soube de Marietta pelo processo judicial (nov/1985) e só comunicou à FDA depois de Tyler.
- **Investigações com viés:** hardware primeiro (microswitch, eletricidade, aquecedor elétrico, bandejas), software por último; "causa desconhecida" aceita em Yakima; correção do problema pontual assumida como suficiente ("sempre há outro bug").
- **Controle de qualidade/documentação fracos:** sem plano de testes documentado; revisão independente de software "talvez impossível"; código-fonte negado a usuários; documentação de software baixa prioridade.
- **Supervisão regulatória lenta/branda:** FDA e CRPB (Canadá) permitiram uso continuado durante o CAP ("dizer 'não use a máquina' é dizer 'você não pode ter seu tratamento'").
- **Condições locais agravantes:** monitor de vídeo desconectado e áudio quebrado em Tyler; operadora fora do bunker.

## 3. Como a investigação foi conduzida (por caso)

| Caso | Quem investigou | O que fez | Resultado |
|---|---|---|---|
| Kennestone (03/06/1985) | Físico do hospital | Examinou paciente (pele quente, depois lesões); ligou à AECL; tentou reproduzir disparando em água e ar, mas qualquer alteração de prescrição desligava o feixe; avisou colegas | AECL: "não é possível". Paciente processou em out/1985. FDA só soube após Tyler. |
| Hamilton (26/07/1985) | Físicos do hospital, AECL, CRPB | AECL inspecionou; achou microswitches do turntable com problema; modificou-os, software e trava; alertou usuários (carta FDA de 01/ago/1985 a 4 usuários) | AECL não reproduziu a falha; afirmou "5 ordens de grandeza". CRPB exigiu mudanças em nov/1985; AECL reduziu retries de 5 para 3 e não instalou o intertravamento independente do turntable. |
| Yakima (dez/1985–jan/1986) | Físico do hospital | Suspeitou bandejas; descartou quimioterapia; fez raio-X de compressa térmica (fios não coincidiam); escreveu à AECL em 31/jan/1986 | AECL (24/fev/1986): impossível; hospital concluiu "causa desconhecida"; máquina seguiu em uso. |
| Tyler 1 (21/03/1986) | Físico do hospital, AECL, empresa independente | AECL testou um dia, não reproduziu; sugeriu choque elétrico; empresa independente descartou aterramento/choque; físico recalibrou (ok) | Máquina volta em 07/04/1986. |
| Tyler 2 (11/04/1986) | Físico (Hager) + operadora | Suspenderam o uso; retornaram à sala à noite e refizeram a sequência por horas até reproduzir "à vontade"; Hager telefonou à AECL | Conexão com edição rápida; medição ~804 rads (câmara saturada) / >4.000 rads; AECL reproduz seguindo instruções e mede 25.000 rads em 2 dias. |
| Yakima 2 (17/01/1987) | Físico do hospital, AECL | Filme sob o paciente; testes com filme reproduzindo a lesão; semana de testes de hardware | AECL concluiu "provavelmente não causado só por hardware"; achou o overflow do Class3. |

## 4. Solução / contenção reais

- **Imediata (Tyler):** carta de 15/04/1986 da AECL: desativar (fita) a tecla seta ↑; FDA rejeitou em 02/05/1986 (não descrevia o defeito/risco). Fabricante reportou à FDA (relatório de acidente em 15/04).
- **CAP (13/06/1986), 6 itens:** corrigir a falha da edição; sample-and-hold desliga após 1 leitura alta (não 3); Malfunctions 1–64 passam a suspender o tratamento; circuito independente de hardware (reset só por administrador) que desliga o modulador em pulso alto; limitar teclas de edição a ↑, backspace e Return; atualizar manuais.
- **CAP rev. 1–5** (12/nov/1986 até 21/jul/1987): 12 itens de software + plano de testes; suspend para dose; mensagens de erro melhores; sem edição em fases críticas; dose-per-pulse; potenciômetro e intertravamentos do turntable; interlock com ímã de 270° para raios-X; botão tipo dead-man para movimento; 23 alterações de software; teste de instalação e de componentes (plano entregue 26/jan/1987).
- **Fev/1987:** FDA emitiu Notice of Adverse Findings (10/02/1987); Canadá e FDA recomendaram interromper o uso rotineiro até o CAP estar completo (Canadá até ago/1987). Recall Classe I.
- **Longo prazo:** mais de 20 alterações de hardware/software/documentação; implementação completa levou mais de 2 anos depois de Tyler; AECL Medical dissolvida em 1988 (Theratronics assume manutenção). Grupo de usuários nascido na reunião da AAPM (1986) e reunião de mar/1987 com demanda de correções em hardware.

## 5. Linha do tempo (condensada)

- 1976 protótipo cabeado; 1982 versão comercial computadorizada; 03/1983 fault tree sem software.
- 03/06/1985 Kennestone (Marietta, GA): 61 anos, elétrons 10 MeV, 15–20 mil rads; mastectomia/perda de braço.
- 26/07/1985 Hamilton (Ontário): 40 anos, 24ª sessão, 13–17 mil rads; morreu em 03/11/1985 (câncer; sem a lesão precisaria prótese de quadril).
- 05–06/09/1985 modificações no turntable; 16/09/1985 carta de "5 ordens de grandeza".
- 12/1985 Yakima: eritema listrado no quadril; 06/01/1986 último tratamento.
- 31/01/1986 carta a AECL; 24/02/1986 resposta negando.
- 21/03/1986 Tyler 1: 9ª sessão, 22 MeV elétrons, 180 rads, 10x17 cm dorso; MALFUNCTION 54; 6 UM contra 202; paciente morreu ~5 meses depois (mielite).
- 07/04/1986 máquina volta.
- 11/04/1986 Tyler 2: 10 MeV, face, ~7x10 cm; "fogo"; coma; morte 01/05/1986.
- 15/04/1986 carta AECL (desativar ↑); 02/05 FDA rejeita; 13/06 CAP; 23/07 FDA pede documentação; 26/09 AECL sem plano de teste; 20/10 memo FDA sobre conhecimento prévio; 12/11 CAP rev.1; 11/12 FDA exige suspensão em dose; 22/12 CAP rev.2.
- 17/01/1987 Yakima 2: 86 rads prescritos, 8–10 mil rads; morte em abril.
- 26/01/1987 plano de testes; 10/02/1987 Notice of Adverse Findings; 03/1987 reunião Toronto (Princess Margaret) com demanda por dose-per-pulse; 06/06/1987 FDA aprova verbalmente CAP; 21/07/1987 CAP rev.5; ago/1987 Canadá libera.

## 6. Lições (Leveson & Turner)
- Não confiar demais em software nem remover intertravamentos de hardware; nenhuma falha única deve causar acidente.
- Investigar software cedo, não por último; exigir trilhas de auditoria e registro de estado.
- Número de risco inventado é perigoso; análise de risco deve incluir software.
- Reportar e analisar incidentes de forma sistemática (hazard log) e compartilhar entre usuários.
- "Corrigir o bug" não basta ("sempre há outro bug"). Culpar "erro humano" ou "erro de software" isoladamente não ajuda.
- Pistas do paciente eram o único sinal; projete para o pior caso.

## 7. Fontes (URLs)
Consultadas por leitura direta de páginas (extrações por resumo de ferramenta):
- Leveson & Turner (1993), partes I a IV, versão HTML MIT: https://web.mit.edu/6.033/2004/wwwdocs/papers/Therac_1.html ; .../Therac_2.html ; .../Therac_3.html ; .../Therac_4.html (a numeração das partes nos HTML não bate bem com a do artigo; ver divergências)
- Leveson (1993) DOI: https://doi.org/10.1109/mc.1993.274940 ; Leveson (2017) "The Therac-25: 30 Years Later": https://dspace.mit.edu/handle/1721.1/115298
- Rose (1994), "Fatal Dose": http://ccnr.org/fatal_dose.html
- Wikipedia (resumo e referências): https://en.wikipedia.org/wiki/Therac-25
- ComputingCases (narrativa Tyler): https://computingcases.org/case_materials/therac/supporting_docs/therac_case_narr/daniel_mccarthy.html
- Resumos acadêmicos: https://cs.union.edu/~fernandc/bio243/docs/THERAC-25.htm ; https://cs.huji.ac.il/w~feit/sem/se11/therac.pdf (PDF escaneado, texto não extraível); https://thedailywtf.com/articles/the-therac-25-incident
- Não acessadas: Safeware Apêndice A (arquivo UCF, bloqueado) e sunnyday.mit.edu (conexão recusada).

## 8. Divergências entre fontes
- **Contador do Yakima 1987:** Leveson fala em variável Class3 (byte) incrementada em Set-Up Test e zero a cada 256ª passagem; Rose descreve uma "housekeeper task" com contador cujo zero = turntable posicionada. Prevalece Leveson.
- **Dose Tyler 1:** Leveson (simulação) 16.500–25.000 rads; Rose 15.000–16.000. **Mortes:** Wikipedia fala de 3 mortes por sobredose; outras fontes: 4 a 5 conforme se inclua Hamilton (morreu de câncer) e Yakima; Tyler 1 e 2 e Yakima 2 = 3 diretas.
- **Dia do Hager:** Rose diz que Hager e a operadora ficaram até tarde na própria sexta (11/04) e ele telefonou à AECL à noite; Leveson diz que a AECL não conseguiu reproduzir "no dia seguinte" e que reproduziu depois das instruções do físico, medindo 25.000 rads dois dias após o acidente.
- **Nome da operadora de Tyler:** nenhuma fonte consultada a nomeia; "Mary Beth Mills" não foi encontrada.
- **Hamilton:** Wikipedia/Leveson dizem causa atribuída a microswitch; Leveson considera erro de software mais provável; Rose cita a mesma correção de AECL.
- **Máquina usada de novo no mesmo dia (Tyler 1):** consta em extração de Leveson; Rose não menciona; tratar como REAL-reportado.
- **Quantidade de retries P:** Hamilton: 5; AECL reduziu a 3 (exigência CRPB). Não está claro qual versão estava em Tyler.
