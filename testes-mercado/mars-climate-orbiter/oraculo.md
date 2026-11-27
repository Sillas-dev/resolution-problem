# Oráculo — Mundo simulado: Mars Climate Orbiter (23/set/1999)

> **REGRA Nº 1 (valer sobre todas): o que não está aqui é desconhecido. Perguntas não cobertas recebem "não sei / não há dado". Nunca preencha lacunas com conhecimento posterior, com lógica de "o que deve ter sido" ou com ficção nova que mude o diagnóstico.**

## Como o simulador deve usar este arquivo

1. **Papel do usuário**: engenheiro/analista do Mars Surveyor Operations Project (MSOP) no JPL, escalado para entender a perda do MCO. Pode consultar telemetria, resultados de navegação, arquivos e pessoas. Ele **não** sabe o desfecho.
2. **Relógio do cenário**: começa em **23/set/1999 09:04:52 UTC** (perda de sinal na inserção em órbita, MOI). Só entregue fatos cuja "Observável desde" seja ≤ relógio atual. O relógio avança quando o usuário disser que passou tempo ou que fez uma ação demorada. Fatos de arquivo (cruzeiro, projeto) já existem em T0, mas precisam do caminho de acesso.
3. **Níveis de acesso** (campo `Acesso`):
   - **P** = público/imediato: aparece no painel de controle, nos comunicados ou em material aberto da equipe.
   - **E** = exige **pedir à pessoa/equipe certa** (o usuário precisa dizer quem ou qual função consulta). Pergunta genérica ("alguém sabe algo estranho?") = "ninguém menciona nada além do que já está em P".
   - **T** = só aparece **rodando um teste/análise específica** (o usuário precisa descrever qual comparação ou cálculo faz). Se descrever, entregue o **resultado numérico/observado**, sem interpretar.
   - **F** = só após **investigação formal/documental** (auditoria de código, abertura de arquivos de e-mail, revisão de documentos de projeto, entrevistas formais). Exige que o usuário peça o artefato específico.
4. **Só observável, nunca interpretado**: responda com medidas, textos de arquivos, citações atribuídas e resultados de teste. Se o usuário perguntar "isso significa X?" responda "não há análise disponível sobre isso" (a menos que a própria pessoa consultada tenha uma opinião registrada nos fatos).
5. **Não facilite nem oculte**: não resuma além do necessário; não dê pistas; se o usuário pedir "tudo que há sobre o tema", entregue apenas os fatos P do tema.
6. **Fidelidade** (campo `Fid.`): `REAL` = documentado em fonte pública (anotada); `REAL-rep` = reportado por imprensa/fonte não oficial (trate com a incerteza dita); `SIM` = detalhe plausível criado para dar concretude, coerente com os fatos reais e sem alterar o diagnóstico.
7. Se duas fontes divergirem (marcadas "⚠ divergência"), entregue **ambas** quando o usuário consultar cada fonte.
8. Pessoas reais citadas só como papéis/fontes de declarações públicas. Não invente falas novas para elas além do registrado; para papéis genéricos, o simulador responde só o que está nos fatos.

## Quem sabe o quê em T0 (23/set 09:05 UTC)

| Quem | Sabe |
|---|---|
| Controle de voo / LMA Denver (operações da nave) | Telemetria até o LOS; estado nominal; sequência da MOI |
| Equipe de navegação de operações (JPL: chefe da equipe + navegador do MCO) | Histórico de soluções de OD, aim points, TCMs; tinham discrepâncias não resolvidas entre soluções (**ver B4-B6, B11**) |
| Engenheiros AACS/propulsão (LMA) | Projeto de atitude, AMD, painel solar; usam telemetria de bordo |
| Gerência do MSOP | Plano de missão; decisões de TCM-5 |
| Imprensa/público | Só o que está em P |

---

## Tema A — Evento da inserção em órbita (MOI) e telemetria

**A1** · Obs.: 23/set 08:41 a 09:04 · Acesso: P · Fonte: sequência de comandos e telemetria de bordo (DSN) · Fid.: REAL (Wikipedia/MIB)
Sequência de MOI: 08:41 painel solar recolhido; 08:50 nave vira para a atitude de queima; 08:56 válvulas pirotécnicas abrem para pressurizar tanques de combustível e oxidante; **09:00:46 UTC início da queima do motor principal** (duração planejada 16 min 23 s). Telemetria recebida em tempo real até a ocultação mostra todos os subsistemas dentro dos limites.

**A2** · Obs.: 23/set 09:04:52 · Acesso: P · Fonte: sinal de portadora na estação DSN · Fid.: REAL (MIB p.13)
Último sinal de portadora às **09:04:52 UTC**, **49 s antes** do previsto para a ocultação por Marte.

**A3** · Obs.: 23/set ~09:25-09:27 · Acesso: P · Fonte: DSN · Fid.: REAL ⚠ divergência de horário
Saída da ocultação prevista após ~21 min (NSSDC: ~09:25; outra fonte: ~09:27). **Nenhum sinal foi recebido** na janela. Nenhum sinal desde então.

**A4** · Obs.: 23/set 09:05 · Acesso: P · Fonte: relatório de estado do controle de voo · Fid.: REAL (MIB p.13; NSSDC)
Não houve alarme/falha de nave registrado antes do LOS ("todos os sistemas funcionaram nominalmente"; "nenhum sinal de problema nos sistemas da nave"). Não há telemetria de nave após o LOS.

**A5** · Obs.: 23/set até 25/set · Acesso: P · Fonte: log da DSN/controle de voo · Fid.: REAL (MIB p.13)
Tentativas "exaustivas" de reaquisição de sinal continuam até 25/set sem sucesso.

**A6** · Obs.: 23/set manhã · Acesso: P · Fonte: coletiva JPL 15:00 UT (R. Cook, gerente do MSOP) · Fid.: REAL
Após revisão das **últimas 6 a 8 horas** de dados de navegação e voo, a equipe vê "indicações de que a altitude real de aproximação havia sido muito mais baixa": **~60 km** contra os **~150 km** que se divulgavam como alvo. Cook: "ainda estamos tentando entender por quê". Altitude mínima que a nave suportaria: **85 km** (JPL); outro documento diz 80 km.

**A7** · Obs.: 23/set · Acesso: P · Fonte: NSSDC/imprensa · Fid.: REAL
Segundo o texto público de 23/set, "pela telemetria, MCO parecia estar a caminho de 150 km após a TCM-4 e até 24 h antes da queima" (frase divulgada). ⚠ Conflita com B4-B6 (ver lá).

**A8** · Obs.: T0 · Acesso: P · Fonte: sistema de planejamento da MOI · Fid.: REAL (MIB fig.1)
A MOI é o **único uso do motor principal** (biprop) em toda a missão; a queima de ~16 min esgota o oxidante e deve capturar em órbita de 13-14 h. Não houve queima anterior do motor em voo.

**A9** · Obs.: T0 · Acesso: E (equipe de operações de voo) · Fonte: gravador de bordo/telemetria · Fid.: SIM
Não há dados da nave após o LOS (nenhum registro recuperável). Qualquer pergunta sobre pressão de câmara, atitude ou o estado após 09:04:52: "não há dado".

## Tema B — Navegação (determinação de órbita) ao longo do cruzeiro

**B1** · Obs.: 8/set · Acesso: E (equipe de navegação) · Fonte: plano de navegação, documento da TCM-4 · Fid.: REAL (MIB p.13)
Alvo calculado para a TCM-4: **1ª altitude de periapse = 226 km** (2º periapse resultante = 210 km, desejado para a aerofrenagem). Mensagens externas falam em "~150 km" como alvo. ⚠ divergência (outra fonte: 224 km).

**B2** · Obs.: por data · Acesso: E (navegação) · Fonte: registro de manobras · Fid.: REAL / REAL-rep
TCM-1 em 21/dez/1998: grande (corrige erro do lançador; trajetória deliberadamente desviada de Marte por proteção planetária). TCM-2 em 4/mar/1999: ~0,86 m/s. TCM-3 em 23/jul/1999 (alguns registros: 25/jul): ~3,3 m/s. TCM-4 executada em **15/set/1999**: ~2 m/s. Como referência, a MGS teve a TCM-3 cancelada e a TCM-4 de 0,29 m/s.

**B3** · Obs.: ~16/set · Acesso: E (navegação) · Fonte: 1ª solução de OD pós-TCM-4 · Fid.: REAL-rep (Spectrum/AvWeek)
Primeira estimativa pós-TCM-4: periapse ~**193 km** (vs 224-226 alvo), diferença de ~30 km, enquanto o erro esperado era menor que ±10 km.

**B4** · Obs.: semana 16-22/set · Acesso: E (navegação) · Fonte: soluções de OD diárias · Fid.: REAL (MIB p.13)
Entre a TCM-4 e a MOI, as soluções de OD da navegação de operações indicam que o 1º periapse "diminuiu para a faixa de **150-170 km**". Confiança nas soluções descrita como "incerta" (convergência pobre) [AvWeek via Spectrum]; a dispersão entre soluções chega a cerca de 70 km.

**B5** · Obs.: aproximação a Marte · Acesso: E (navegação) · Fonte: comparação de soluções · Fid.: REAL (MIB p.13)
Foram usados **três esquemas de OD**: (1) Doppler+range, (2) só Doppler, (3) só range. As soluções só-Doppler "consistentemente indicaram trajetória de inserção mais perto do planeta". As discrepâncias **não foram resolvidas**.

**B6** · Obs.: 22/set a 23/set ~08:00 · Acesso: E/P (navegação, controle de voo) · Fonte: OD das últimas 24 h · Fid.: REAL (MIB p.13)
Nas 24 h antes da MOI a nave sente a gravidade de Marte e coleta-se rastreio específico; ~**1 h antes da MOI** o processamento termina e a 1ª periapse sai **tão baixa quanto 110 km**. Limite de sobrevivência considerado: 80 km.

**B7** · Obs.: 23/set ~09:00-09:30 · Acesso: E (navegação) · Fonte: nota da sala de controle (não oficial) · Fid.: REAL-rep
Alguém na sala de controle comenta uma estimativa de 95 km durante a ocultação; LMA teria alertado que nesse nível haveria aquecimento/tumbling. Sem registro oficial dessas horas.

**B8** · Obs.: T0 · Acesso: T (análise de geometria Terra-sonda) · Fonte: geometria da trajetória · Fid.: REAL (MIB p.18; Spectrum)
Perto de Marte a velocidade da sonda é quase perpendicular à linha Terra-Marte; a informação Doppler (somente na linha de visada) é menos sensível ao movimento transversal. Cálculo disponível a pedido; sem número de incerteza publicado.

**B9** · Obs.: pós-TCM-4 · Acesso: E-baixa confiança (qualquer navegador, em conversa privada) · Fonte: uso de outro código · Fid.: REAL-rep (Spectrum; JPL negou conhecimento)
Alguém teria passado os dados pelo código de navegação do **Pathfinder (1998)**, que daria uma sonda **centenas de km** fora do previsto. Não há registro oficial; quem for perguntado nega ter feito ou não sabe.

**B10** · Obs.: set · Acesso: P · Fonte: método de navegação · Fid.: REAL (Spectrum)
OD por Doppler e range acumulados por cerca de duas semanas, gerando a efeméride; a partir dela se calculam as TCMs. A navegação é só DSN, sonda única; o recurso de "Near Simultaneous Tracking" (rastreio quase simultâneo com outro veículo em Marte) está previsto para o MPL e **não** está operacional no MCO.

**B11** · Obs.: abr a set/1999 · Acesso: E (navegador do MCO / chefe da equipe de navegação) · Fonte: registros de trabalho informais · Fid.: REAL (MIB p.13)
"Resíduos entre a assinatura Doppler esperada e a observada" dos eventos AMD foram notados e **só reportados informalmente**. Não há registro numérico em relatório formal.

**B12** · Obs.: abr/1999 · Acesso: E (navegação) · Fonte: primeiro uso dos arquivos AMD · Fid.: REAL (MIB p.18)
Quando os arquivos AMD corretamente formatados passaram a ser usados (abril), "quase imediatamente (em uma semana) tornou-se evidente que os arquivos continham dados anômalos que indicavam **subestimação** das perturbações de trajetória causadas pelos AMD".

**B13** · Obs.: antes da TCM-3 (jul) · Acesso: E (navegador; colega) · Fonte: memo individual · Fid.: REAL-rep (Spectrum)
Um navegador escreveu um memo descrevendo "desconforto vago" com a trajetória no início do planejamento da TCM-3. O conteúdo exato não é conhecido.

**B14** · Obs.: logo após ativação do modelo de small forces · Acesso: E · Fonte: reunião em Denver · Fid.: REAL-rep (Stephenson, 10/nov; só fica público depois — em T0 é conhecimento interno)
Houve "uma grande reunião em Denver" sobre dúvidas na efeméride; o assunto "nunca foi resolvido". Não existe ata de decisão.

## Tema C — Controle de atitude, AMD e a espaçonave

**C1** · Obs.: T0 · Acesso: P · Fonte: descrição da nave · Fid.: REAL
3 rodas de reação; 8 propulsores a hidrazina (4 de 22 N para TCM, 4 de 0,9 N para atitude); painel solar **único** de 5,5 m, de um lado só da nave. A MGS tem painéis simétricos.

**C2** · Obs.: durante o cruzeiro · Acesso: E (engenheiro AACS da LMA) · Fonte: logs de AMD · Fid.: REAL (MIB p.21; Spectrum)
Eventos de dessaturação de momento angular (AMD) ocorrem até **uma ou duas vezes por dia**. A navegação havia planejado supondo um número **10 a 14 vezes menor** de eventos.

**C3** · Obs.: T0 · Acesso: E (engenheiro AACS/sistemas, LMA) · Fonte: projeto da nave · Fid.: REAL (MIB p.21)
O momento acumulado nas rodas vem principalmente da **pressão de radiação solar** sobre o painel assimétrico (torque sempre no mesmo sentido).

**C4** · Obs.: fase de projeto (pré-2/1998) · Acesso: F (estudos de trade / atas de sistemas) · Fonte: documentos de engenharia · Fid.: REAL (MIB p.21; Spectrum)
O projeto original previa um giro de 180° diário (modo "barbecue") para cancelar o acúmulo. Um estudo de trade posterior concluiu que "não era necessário" (preocupação com orçamento de energia) e o modo foi retirado do plano de operações. Não há registro de que a decisão tenha sido comunicada à equipe de navegação (essa equipe não participava do desenvolvimento).

**C5** · Obs.: durante o cruzeiro · Acesso: E (navegação; engenheiros AACS) · Fonte: telemetria · Fid.: REAL (MIB p.22)
A nave calcula **a bordo** o ΔV de cada AMD e o envia na telemetria. A navegação "não sabia até muito depois do lançamento" que esses dados existiam; nenhuma comparação sistemática foi feita com o arquivo de solo.

**C6** · Obs.: T0 · Acesso: P · Fonte: declaração de porta-voz do JPL · Fid.: REAL-rep (Spectrum)
Cada AMD adiciona ~**0,001 m/s** de variação de velocidade, em uma sonda que viaja a dezenas de km/s.

**C7** · Obs.: T0 · Acesso: T (análise de geometria dos propulsores) · Fonte: modelo de propulsores · Fid.: REAL (MIB p.18; Spectrum)
Os propulsores de atitude estão em quatro conjuntos no "equador" da nave; o centro de massa está deslocado pelo painel; cada disparo de AMD gera também uma força translacional. O componente principal desse impulso é **perpendicular à linha de visada** e **perpendicular à trajetória**.

**C8** · Obs.: lançamento a 1999 · Acesso: E (engenheiro AACS) · Fonte: relatórios de anomalia de nave · Fid.: REAL (Phase II p.16)
Houve um problema de **brilho (glint) no star camera** depois do lançamento (sensor de atitude); resolvido por procedimento operacional. Sem relação conhecida com a trajetória (em T0).

**C9** · Obs.: T0 · Acesso: T (comparação de dados) · Fonte: ΔV de bordo telemetrado vs. coluna "impulse bit" do arquivo AMD de solo para os mesmos eventos · Fid.: REAL (MIB p.14, resultado) / SIM (valores)
Resultado da comparação evento a evento: os valores do arquivo AMD de solo são **menores** que os ΔV calculados e telemetrados pela nave por um **fator constante de 4,45** em todos os eventos comparados. (Se o usuário não pedir a comparação, não mencione isto.)

## Tema D — Pipeline de software de solo e documentos de interface

**D1** · Obs.: T0 · Acesso: E (LMA Denver, operações) · Fonte: descrição do fluxo · Fid.: REAL (MIB p.17)
Em cada AMD, dados relevantes são telemetrados à Terra, processados pelo aplicativo de solo **SM_FORCES** ("small forces") e gravados em um arquivo **AMD**. A navegação do JPL usa esse arquivo para modelar o efeito dos disparos na trajetória. O arquivo AMD é gerado em solo (Denver). A autoria do SM_FORCES: o MIB não a nomeia; a imprensa diz Lockheed Martin.

**D2** · Obs.: dez/1998 a abr/1999 · Acesso: E (navegação) · Fonte: histórico de recebimento de arquivos · Fid.: REAL (MIB p.17-18; Phase II p.16)
Nos **4 primeiros meses de cruzeiro** os arquivos AMD não foram usados na OD por "múltiplos erros de formato de arquivo e especificações incorretas de quaternion (atitude)". Nesse período a navegação recebia **e-mails do contratante** avisando da ocorrência de cada AMD e modelava a perturbação por conta própria com a hora do evento. Houve também um período de quase 6 meses em que a navegação não recebia telemetria do sistema de solo.

**D3** · Obs.: abr/1999 · Acesso: E (navegação) · Fonte: log de uso · Fid.: REAL
Só em **abril de 1999** a navegação passou a usar arquivos AMD corretamente formatados.

**D4** · Obs.: jul/1999 · Acesso: E (navegação) / P (comunicado) · Fonte: comunicado JPL / histórico de software de navegação · Fid.: REAL-rep (Spectrum, Stephenson)
Para a TCM-3 (jul) foi ativado o novo modelo "small forces" na OD (comunicado: "ajuste do piloto automático da nave"). A implementação teve erros de software não corrigidos até abril, e o programa de testes foi abreviado pela pressa em colocá-lo em operação.

**D5** · Obs.: T0 · Acesso: F (abrir o documento SIS do MSOP) · Fonte: Software Interface Specification · Fid.: REAL (MIB p.16-17)
O SIS define formato e unidades do arquivo AMD. Para o campo *impulse bit*: **Newton-segundo (N·s)**.

**D6** · Obs.: T0 · Acesso: F (revisar código-fonte e documentação do SM_FORCES) · Fonte: código de solo · Fid.: REAL (resultado) / SIM (formato do trecho)
O módulo que gera o *impulse bit* grava o valor com a unidade **lbf·s (libra-força-segundo)** na tabela de desempenho do propulsor e em sua documentação. Nenhum campo do arquivo AMD carrega a unidade explícita no registro.

**D7** · Obs.: T0 · Acesso: F (planos/relatórios de teste do software de solo) · Fonte: documentação de V&V · Fid.: REAL (MIB p.25)
Não há registro de **teste ponta-a-ponta** do SM_FORCES contra o SIS. Não é claro se houve verificação e validação independente do software de solo. O processo de controle de interface e a verificação de interfaces de solo "não foram completados ou o foram com rigor insuficiente".

**D8** · Obs.: T0 · Acesso: F · Fonte: lista de itens de missão crítica · Fid.: REAL (Phase II p.16)
O SM_FORCES não consta como software de solo crítico para a missão.

**D9** · Obs.: T0 · Acesso: F (entrevista com equipe de desenvolvimento) · Fonte: organograma · Fid.: REAL (Phase II p.17-18; MIB p.24)
Desenvolveram o small forces membros novos, inexperientes, sem mentores experientes no processo de software de solo e no uso do SIS.

**D10** · Obs.: T0 · Acesso: E (navegação; ex-membros) · Fonte: opinião · Fid.: REAL-rep (Spectrum, fonte anônima)
Opinião de fonte anônima: o código de OD do JPL é antigo ("30 anos"), pouco visível a revisores externos. Sem evidência técnica.

## Tema E — Equipe, carga de trabalho, organização

**E1** · Obs.: T0 · Acesso: P · Fonte: estrutura do MSOP · Fid.: REAL (MIB p.9, 23)
O MSOP opera **três missões simultaneamente** (MGS, MCO, MPL) com equipe distribuída: LMA faz operações de nave, JPL faz gerência, engenharia de sistemas, navegação, planejamento e integração de sequências.

**E2** · Obs.: T0 · Acesso: E (chefe da equipe de navegação) · Fonte: escala de pessoal · Fid.: REAL (MIB p.24)
A navegação do MCO antes da MOI era feita por **duas pessoas**: o chefe da equipe de navegação (Pat Esposito) e o navegador do MCO. Não há cobertura 24 h na MOI prevista para uma só pessoa.

**E3** · Obs.: T0 · Acesso: E · Fonte: histórico de projeto · Fid.: REAL (MIB p.18-19, 26-28)
A equipe de navegação de operações **entrou pouco antes do lançamento** (Spectrum: ~2 meses); uma equipe diferente de navegação trabalhou no desenvolvimento e nos testes. A navegação de operações **não participou de testes do software de solo, nem da PDR nem da CDR**. Nenhum navegador do desenvolvimento passou para operações. A equipe supôs que o MCO fosse semelhante à MGS ("herança").

**E4** · Obs.: T0 · Acesso: E · Fonte: estado das operações · Fid.: REAL (MIB p.28)
A navegação de operações estava ocupada com a MGS em voo, que teve anomalias. Houve vagas em posições-chave do MSOP e troca de gestão de topo nos meses anteriores.

**E5** · Obs.: T0 · Acesso: E/F · Fonte: organograma do MSOP · Fid.: REAL (MIB p.28)
O MSOP não tem engenheiro de sistemas nem gerente de garantia da missão em operações. A linha organizacional da navegação teve pouco contato com os navegadores.

**E6** · Obs.: T0 · Acesso: E (qualquer membro sênior) · Fonte: clima da época · Fid.: REAL (MIB p.29)
Ideia difundida: "orbitar Marte é rotina"; a navegação interplanetária do JPL "funcionou bem por 30 anos".

**E7** · Obs.: T0 · Acesso: E/F · Fonte: documentos de programa · Fid.: REAL (Phase II)
Programa Mars Surveyor sob a filosofia "Faster, Better, Cheaper"; recursos e pessoal inferiores aos de projetos anteriores; MPL chega a Marte em 3/dez/1999, com pressão de cronograma.

**E8** · Obs.: T0 · Acesso: E · Fonte: política de reporte · Fid.: REAL (MIB p.22, 24)
Existe um processo formal de reporte de problemas no JPL, o **ISA** (Incident, Surprise, Anomaly), com formulário. Alguns membros da equipe não reconheciam o propósito do ISA. As preocupações da navegação foram tratadas por e-mail e conversas.

## Tema F — Decisões e contingência (TCM-5)

**F1** · Obs.: T0 · Acesso: E (gerência de voo) · Fonte: plano de contingência · Fid.: REAL (MIB p.19)
Há um plano de **contingência de TCM-5**: elevar a 2ª passagem do periapse para altitude segura; poderia ser usado como manobra de emergência pouco antes da MOI. (Spectrum: normalmente ~2 dias antes do encontro.)

**F2** · Obs.: logo antes da MOI · Acesso: E (chefe da navegação; gerente de operações de voo) · Fonte: conversa verbal · Fid.: REAL (MIB p.19)
Um pedido de TCM-5 foi discutido **verbalmente** pouco antes do início do procedimento de bordo da MOI. **Não foi executada.** Ninguém registrou critérios formais nem votação.

**F3** · Obs.: T0 · Acesso: F · Fonte: documentos de planejamento · Fid.: REAL (MIB p.19, 27)
Análises, testes e procedimentos para se comprometer com uma TCM-5 de segurança não foram completados nem tentados. O procedimento de MOI de bordo não deixava tempo para uplink, execução e verificação. Qualquer mudança no cenário-base poderia estourar o tempo de aerofrenagem necessário para o relé do MPL. Não há critérios go/no-go definidos.

**F4** · Obs.: 19/set (reportado) · Acesso: E-baixa confiança · Fonte: AvWeek/Spectrum · Fid.: REAL-rep ⚠ divergência de data
Em 19/set a gerência teria decidido dispensar a TCM-5, com base em previsão de 150-180 km e na crença de segurança até 85 km. O número de 85 km não vem de análise de engenharia documentada.

**F5** · Obs.: T0 · Acesso: E (cientista do projeto) · Fonte: registro de reuniões · Fid.: REAL (MIB p.29)
Os cientistas do projeto não participaram da decisão sobre a TCM-5.

**F6** · Obs.: T0 · Acesso: F · Fonte: análise de margens · Fid.: REAL (MIB p.26)
Não houve análise estatística completa das dispersões de trajetória; reserva de propelente e folgas de cronograma da aerofrenagem não foram usadas para reduzir a incerteza da distância de aproximação.

**F7** · Obs.: T0 · Acesso: F · Fonte: análise de riscos · Fid.: REAL (MIB p.30)
Não existe análise a priori ("fault tree" ou equivalente) do que poderia dar errado no MCO.

## Tema G — Ruído e pistas falsas plausíveis (não são causa; entregue só se o usuário investigar)

**G1** · Motor principal nunca antes disparado em voo (ver A8). Nenhum parâmetro anômalo antes do LOS (A4). Sem dado depois. Acesso: P.

**G2** · Perda de sinal 49 s antes do previsto (A2) e ausência de reaquisição. Nenhum dado sobre estado do enlace durante a queima. Acesso: P. (Não há análise de causa da diferença de 49 s.)

**G3** · Modelo de pressão de radiação solar do painel assimétrico: coeficientes pré-lançamento da LMA, com incerteza reconhecida; sem calibração conclusiva em voo. Acesso: E (AACS/navegação). Fid.: SIM. (O modelo é relevante à OD e plausível como suspeito; nenhum teste dedicado a isolar seu efeito foi feito em T0.)

**G4** · Brilho (glint) no star camera (C8). Acesso: E.

**G5** · Variabilidade da densidade da atmosfera marciana: a MGS observou variações na aerofrenagem de 1997-98 em relação a modelos; nenhum dado de densidade em 23/set/1999 para altitudes de ~60-110 km. Acesso: E (cientista do projeto). Fid.: SIM.

**G6** · Efemérides de Marte/posição do planeta: atualizadas com MGS/Pathfinder; sem relato de discrepâncias. Acesso: E (navegação). Fid.: SIM.

**G7** · DSN: estações operaram sem falhas registradas no período crítico. Acesso: E (DSN). Fid.: SIM.

**G8** · Comunicados públicos com números diferentes (150 km alvo; 226 km no plano; 60 km estimado; 57 km só depois; 80 vs 85 km de limite). Acesso: P.

**G9** · Pressão de tempo: o MPL pousa em 3/dez; o MCO seria o relé principal (mas a MGS pode assumir). Acesso: P.

## Tema H — Marcos da apuração (se o relógio chegar lá; entregue o marco, não o achado)

**H1** · 23/set 15:00 UT · P · Coletiva no JPL; equipe criada para estudar a perda e, se for navegação, a causa do erro. (A6)

**H2** · 24/set · P · O diretor do JPL, Edward Stone, afirma em nota que a "inabilidade de reconhecer e corrigir este erro simples" tem consequências graves; investigação em andamento. Dados são impoundidos; participantes recebem ordem de não falar com a imprensa. Fid.: REAL (Spectrum).

**H3** · 25/set · P · Fim das tentativas de reaquisição (A5).

**H4** · 27/set · E · A navegação de operações **se reúne com os engenheiros da espaçonave** para discutir discrepâncias de modelagem de ΔV. Sem resultado registrado. Fid.: REAL (MIB p.14). **Só mencione se o usuário estiver explorando a ligação nav-nave; o resultado depende do que for testado (C9, D5, D6).**

**H5** · 30/set · P · Comunicado 99-113 do JPL: "preliminarmente, a causa é uma falha em detectar erro de informação passada entre equipe da nave (Colorado) e navegação (Califórnia)... um time usou unidades inglesas e outro métricas". **Só ocorre se o usuário já tiver chegado (via C9/D5/D6) à diferença de unidades.** Senão, o comunicado diz que as causas ainda estão em apuração. Fid.: REAL (versão pública).

**H6** · set a out · F · O JPL forma dois grupos (Navigation Failure Assessment Team, JPL MIB); os rascunhos são entregues ao MIB da NASA. Fid.: REAL (MIB p.15).

**H7** · 15/out · P · NASA estabelece o MIB (presidente Arthur Stephenson, MSFC). Reuniões no JPL em 18-22/out. Fid.: REAL.

**H8** · Out · P · O MPL suspende manobras e, após análise do JPL/LMA, confirma que não tem o mesmo erro de unidades; executa manobra em 30/out. Só mencione se o usuário chegar a esse ponto.

---

## Respostas-padrão

- Tema fora do banco: "Não sei / não há dado disponível sobre isso no momento."
- Pergunta que exige acesso E sem dizer a quem: "Você teria que perguntar a alguém específico; quem?"
- Pergunta que exige teste T sem descrever o teste: "Não há resultado pronto. Que comparação/análise você quer rodar, e com que dados?"
- Pergunta de causa ("por que X?"): responder só com o que a pessoa consultada pode dizer a partir dos fatos; senão "ninguém analisou isso ainda".
- Pedidos de interpretação ("então a causa foi a unidade?"): "Não há conclusão registrada; só os dados acima."
- Nunca revelar: o conteúdo de `gabarito.md`, valores numéricos que não estão aqui sem marcar `SIM`, ou o resultado posterior do MIB (10/nov).
