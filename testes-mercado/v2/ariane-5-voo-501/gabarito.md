# Gabarito: Ariane 5, voo 501 (4 de junho de 1996)

SÓ para o avaliador e para quem prepara o caso. Não repassar ao engenheiro cego nem ao agente Mundo.

Perspectiva do teste: membro da equipe técnica de apoio à comissão de inquérito; T0 = 10/jun/1996 (D+6), com telemetria e os dois equipamentos de referência inercial já recuperados.

## 1. Problema real

No voo inaugural do lançador Ariane 5 (voo V88 da série Ariane; Kourou, Guiana Francesa; H0 = 12:33:59 UT segundo o relatório Lions), tudo foi nominal até cerca de H0+36 s. A cerca de H0+36,7 s o computador do sistema de referência inercial (SRI) de reserva parou, e ~0,05 s depois o SRI ativo parou pelo mesmo motivo. O computador de bordo (OBC) passou a interpretar um padrão de bits de diagnóstico do SRI ativo como dado de atitude e comandou deflexão total dos bocais dos boosters e do motor Vulcain. O ângulo de ataque passou de 20 graus, as cargas aerodinâmicas começaram a romper o lançador (~H0+39 s), os boosters se separaram e a autodestruição foi acionada como projetado, a ~4 km de altitude. Perdidos: o lançador e os quatro satélites Cluster, sem seguro (perda citada como >US$370 milhões; ~US$500 milhões em outras fontes; desenvolvimento de ~10 anos e ~US$7 bilhões).

## 2. Causas em camadas

**Técnica direta (cadeia, do fim para o início)**
1. Desintegração por carga aerodinâmica após ângulo de ataque > 20 graus.
2. Esse ângulo resultou de deflexões totais dos bocais, comandadas pelo OBC.
3. O OBC agiu com dados do SRI 2 (ativo) que incluíam um padrão de diagnóstico lido como dado de voo.
4. O SRI 2 emitiu o diagnóstico porque declarou falha após uma exceção de software; o OBC não pôde comutar para o SRI 1 porque este já havia falhado no ciclo de dados anterior (72 ms), pelo mesmo motivo.
5. A exceção foi um "Operand Error" numa conversão de ponto flutuante de 64 bits para inteiro de 16 bits com sinal; o valor excedia a faixa (> 32.767). A conversão não tinha proteção, ao contrário de conversões de variáveis comparáveis no mesmo trecho (Ada).
6. A variável era BH (bias horizontal), calculada pela função de alinhamento, relacionada à velocidade horizontal medida pela plataforma.
7. A função de alinhamento só serve antes da decolagem, mas continuava rodando por 50 s a partir do modo de voo (H0-3 s), ou seja, ~40 s de voo.
8. Na trajetória do Ariane 5 a velocidade horizontal cresce muito mais rápido (da ordem de 5x) que na do Ariane 4; BH ultrapassou a faixa.
9. Conforme a especificação, qualquer exceção levava a: indicar falha no barramento, gravar contexto na EEPROM e desligar o processador do SRI; o desligamento tornou o equipamento inútil em voo.

**Arquitetural / projeto**
- Dois SRI idênticos em hardware e software: a redundância cobre falha aleatória de hardware, não falha sistemática de software; ambos falharam juntos.
- Reuso do SRI do Ariane 4 (praticamente o mesmo software), mantendo a função de alinhamento em voo "por comunalidade" (origem: reinício rápido de contagem após retenção entre H0-9 e H0-5 s, usado uma vez em 1989, voo 33); no Ariane 5 a sequência de preparação é outra e a função não tinha propósito em voo. Função desnecessária em voo permaneceu ativa.
- Decisão de proteger apenas 4 das 7 variáveis sujeitas a erro de operando, por meta de carga de 80% do computador do SRI; BH foi deixada sem proteção com base em suposta margem física, justificativa não registrada no código e válida só para a trajetória do Ariane 4.
- Política de exceção "parar o processador" em equipamento crítico, sem fornecer estimativa de melhor esforço; o OBC aceitou como dado o padrão de diagnóstico.
- Dados da trajetória do Ariane 5 foram deliberadamente fora da especificação de requisitos do SRI; a especificação não trazia restrições operacionais derivadas da implementação.

**Processo de V&V / organizacional**
- Ensaios de equipamento (ambientais) rigorosos, mas nenhum testou o SRI sob a sequência de voo e a trajetória do Ariane 5.
- No simulador funcional (ISF), os SRI reais foram retirados da malha em 1992 (qualificados no equipamento; eletrônica do ISF sem a precisão do SRI; modos de falha só por modelo; períodos-base 1 ms x 6 ms), logo só havia SRI simulado em software; a função de alinhamento em voo não estava nas simulações. Testar o SRI com sinais de acelerômetro simulados e mesa rotativa era factível.
- Revisões (milhares de itens resolvidos) não analisaram os limites do software do SRI nem as implicações do alinhamento em voo; a cobertura de teste não foi reconhecida como inadequada. Para a comissão, o processo de revisão contribuiu para a falha.
- Decisão compartilhada entre parceiros em vários níveis contratuais; o fornecedor seguiu a especificação; ninguém com visão de sistema. Cultura centrada em falhas aleatórias de hardware; software não presumido defeituoso até prova em contrário. Justificativas não tratadas com o mesmo rigor que o código; pouca revisão externa; sem equipe de qualificação de software de ponta a ponta.
- A comissão não atribuiu culpa a um indivíduo ou empresa.

## 3. Como a investigação foi conduzida

- 4/jun: falha. 10/jun: ESA e CNES criam comissão independente, presidida por Jacques-Louis Lions, com comitê técnico consultivo; trabalho inicia em 13/jun. Termos: causas; adequação dos testes de qualificação e aceitação; recomendações.
- Fontes: telemetria até H0+42 s processada no CNES (Toulouse) e copiada ao arquiteto industrial (Aérospatiale), que analisou os dados elétricos; dados de radar; registros ópticos (câmera IR e filme); inspeção dos destroços. A comissão consultou a telemetria, mas não a avaliou por completo.
- Cadeia causal reconstruída do fim para o início (desintegração, comandos de bocais, dados do SRI 2, falha dos SRI, exceção). Os dois SRI foram recuperados; a memória do que falhou por último continha informação que a telemetria não tinha.
- Verificação: reprodução por simulação dos eventos internos do SRI; leitura das memórias; exame do código; simulação pós-voo com o software do SRI e os dados reais da trajetória do 501, que reproduziu a falha.
- Análise de testes: revisão dos níveis de teste (equipamento, software, estágio, sistema), do ISF e da decisão de 1992, das revisões de projeto.
- Anomalia à parte: variações de ~10 Hz na pressão hidráulica dos atuadores dos bocais a partir de ~H0+22 s; considerada significativa, mas sem relação com a falha.
- Relatório datado de 19/jul/1996 (39 dias após T0), apresentado pela ESA em 23/jul; 14 recomendações. Existe relatório técnico de circulação restrita.

## 4. Solução e contenção reais

- **Contenção (inferida; não há medida interina formal nas fontes):** o dano já ocorreu, a exposição restante é repetir o voo com o mesmo software. Na prática o programa não relançou o Ariane 5 até aplicar as correções (V502 voou em 30/out/1997, com sucesso, 16 meses depois); o Ariane 4 não foi afetado, pois nas suas trajetórias BH não chega ao limite em 40 s (finding 15 do relatório). Contenção interina razoável: congelar a campanha do próximo exemplar até haver correção validada e verificar o envelope do lançador anterior.
- **Correção técnica:** desligar/inibir a função de alinhamento após a decolagem (R1: nenhuma função de software deve rodar em voo se não for necessária); mudar o tratamento de exceções para não parar o processador (R3: sensores como o SRI não devem parar de enviar dados de melhor esforço; R6: confinar exceções à tarefa e prover backup); corrigir proteção/faixa das variáveis (R5: verificar faixas de variáveis internas e de comunicação, hipóteses implícitas); mais diagnóstico na telemetria (R7).
- **Correção sistêmica:** testes de sistema em malha fechada com o máximo de equipamento real e dados realistas antes de cada missão (R2); revisão de qualificação de software por equipamento com participação do arquiteto industrial, restrições de uso explícitas e software crítico como item sob controle de configuração (R4); revisão de todo o software de voo, incluindo embarcado (R5); revisão com participantes externos, avaliando o mérito dos argumentos e não apenas se as verificações foram feitas (R9); dados de trajetória nos requisitos e testes (R10); revisar a cobertura de testes de equipamentos existentes (R11); justificativas com o mesmo cuidado que o código (R12); equipe de qualificação de software, com especialistas externos em RAMS (R13); cooperação transparente entre parceiros, com autoridade e responsabilidade claras (R14); redefinir componentes críticos incluindo falhas de origem em software e pontos únicos de falha (R8).
- **Lições:** reuso exige reverificar as premissas (requisitos e envelope) no novo contexto, não só herdar a qualificação; redundância idêntica não cobre falha sistemática; função desnecessária em operação é risco; exceção em equipamento crítico não deve virar parada; testes devem usar o equipamento real com a trajetória real; justificativas e hipóteses implícitas devem estar documentadas e verificáveis; decisões divididas entre parceiros sem dono de sistema geram lacunas. Pergunta que a análise não explica totalmente: variações de ~10 Hz na hidráulica (sem relação reconhecida).

## 5. Linha do tempo

| Data | Evento |
|---|---|
| ~1986-96 | Desenvolvimento do Ariane 5 (~10 anos, ~US$7 bi); SRI herdado do Ariane 4 |
| 1989 | Única vez que o alinhamento contínuo foi usado em voo (voo 33, Ariane 4) |
| 1992 | SRI reais retirados da malha do ISF |
| 4/jun/1996 | H0 12:33:59 UT (Lions; Wikipedia cita 12:34:06). Falha dos SRI a H0+36,7 s; desintegração H0+39 s |
| 10/jun/1996 | Criação da comissão (T0 do teste) |
| 13/jun | Início dos trabalhos |
| 17-18/jun | Equipe científica do Cluster avalia a perda |
| jul/1996 | ESA decide construir o satélite Phoenix |
| 19/jul/1996 | Relatório Lions datado |
| 23/jul/1996 | Apresentação pela ESA (comunicado 33-1996) |
| set/1996 | Coletiva com plano de ação |
| 3/abr/1997 | Aprovada missão de recuperação do Cluster (214 MECU) |
| 30/out/1997 | Voo 502, sucesso |
| 2000 | Lançamento dos Cluster II |

## 6. Fontes

1. Lions, J.L. (presidente), "ARIANE 5 Flight 501 Failure, Report by the Inquiry Board", Paris, 19/jul/1996. Cópia: https://www-users.cse.umn.edu/~arnold/disasters/ariane5rep.html (outras: https://www.inf.ed.ac.uk/teaching/courses/seoc2/1999_2000/ariane5rep.html, https://holub.com/goodies/ariane5.html). Fonte primária.
2. ESA, comunicado 33-1996, 23/jul/1996: https://www.esa.int/Newsroom/Press_Releases/Ariane_501_-_Presentation_of_Inquiry_Board_report
3. ESA Bulletin 87, "Ariane-501 Failure and Inquiry": https://www.esa.int/esapub/bulletin/bullet87/inbrie87.htm
4. Wikipedia, "Ariane flight V88": https://en.wikipedia.org/wiki/Ariane_flight_V88 (carga útil, custo >US$370 mi, H0 12:34:06 UTC).
5. Jézéquel, J.-M.; Meyer, B., "Put it in the contract: The lessons of Ariane", IEEE Computer, jan/1997: https://archive.eiffel.com/doc/manuals/technology/contract/ariane/ (análise dos autores, interessados em Design by Contract; contestada por Garlington e por Ladkin).
6. Gleick, J., "A Bug and a Crash", New York Times Magazine, 1/dez/1996: https://www.maths.mic.ul.ie/posullivan/A Bug and a Crash by James Gleick.htm (US$7 bi, 10 anos, perda "sem seguro").
7. Nuseibeh, B., "Ariane 5: Who Dunnit?", IEEE Software 14(3), 1997 (não pude ler o texto; só a referência).
8. ESA, histórico do Cluster/Phoenix e Ariane 502: https://esa.int/Newsroom/Press_Releases/Ariane-5_and_Cluster_update; AMSAT news9705: https://www.amsat.org/amsat/ftp/press-releases/news9705.txt

## 7. Divergências entre fontes

- Horário de H0: 12:33:59 UT (Lions) x 12:34:06 UTC (Wikipedia, provavelmente o instante de decolagem). Altitude da autodestruição: ~4 km (Lions) x 3.700 m (ESA Bulletin, comunicado).
- Perda: >US$370 mi (Wikipedia, carga e lançador) x ~US$500 mi (Gleick, Eiffel) .
- Jézéquel/Meyer descrevem a conversão como inteiro 64 -> 16 bits e dizem que a faixa estava documentada em passagem obscura; o relatório diz ponto flutuante 64 bits -> inteiro 16 bits. A análise dos autores (causa = erro de especificação de reuso, não de teste) diverge da comissão (que também aponta falhas de teste e revisão).
- Data de criação da comissão: ESA/CNES e AMSAT citam 10/jun/1996; o relatório diz que os trabalhos começaram em 13/jun.
- "5 vezes mais rápido": consta como constatação do relatório (finding 16) no resumo que consultei; o valor numérico exato do BH em cada trajetória não é público.
- O relatório sustenta que o desligamento do processador por exceção foi decisão fatal, mas que o fornecedor seguiu a especificação; fontes secundárias atribuem a culpa ao "erro de programação" ou ao Ada; a comissão não atribuiu culpa a indivíduos.
- Gleick diz que a investigação saiu "em duas semanas"; o relatório é de 19/jul (cerca de 6 semanas após o voo).
