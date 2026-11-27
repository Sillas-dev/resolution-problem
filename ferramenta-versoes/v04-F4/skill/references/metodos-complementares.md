# Métodos complementares — **[complementar — fora da base]**

Nenhum dos métodos abaixo está documentado na wiki da Base de conhecimento (verificado: não há Ishikawa, 8D, PDCA, Pareto, 5W2H, FTA, análise de mudanças, análise de barreiras nem bisseção). São técnicas clássicas e amplamente conhecidas, incluídas porque a regra do setup é "usar a melhor ferramenta para cada necessidade". Sempre rotule como `[complementar — fora da base]` na sessão e sugira, no fechamento do caso, ingerir uma fonte sobre o método se ele virar recorrente.

---

## Ishikawa (diagrama de causa e efeito / espinha de peixe) — 6M
**Quando usar:** efeito claro, muitas causas possíveis de naturezas diferentes, e o grupo tende a parar na primeira causa lembrada.
**Como:**
1. Escreva o efeito (problema definido na Fase 2) na "cabeça" do peixe.
2. Para cada categoria, pergunte "o que aqui pode contribuir para o efeito?":
   - **Método** (processo, regra, instrução) · **Máquina/Ferramenta** (equipamento, sistema, software) · **Material/Insumo** (entrada, informação, dado) · **Mão de obra/Pessoas** (habilidade, carga, comunicação — sem culpar indivíduos) · **Meio ambiente/Contexto** (físico, social, regulatório, clima) · **Medição** (indicador, instrumento, critério).
   - Para serviços/vida pessoal, renomeie livremente (ex.: Rotina, Recursos, Pessoas, Ambiente, Informação, Tempo).
3. Aprofunde cada causa com "por quê?" (2–3 níveis).
4. Marque as 3–5 causas mais prováveis **como hipóteses** e passe para testes na tabela de hipóteses da Fase 3.
**Armadilhas:** virar lista de palpites; tratar todas as espinhas como igualmente prováveis; esquecer de transformar em hipótese testável.
**Combina com:** 5 Porquês (para aprofundar cada espinha) e Pareto (para priorizar).

## 8D (8 Disciplinas)
**Quando usar:** falha/incidente repetível que exige contenção imediata, correção e prevenção documentadas (qualidade, serviço, operação).
**Passos:** D0 preparar e avaliar emergência → D1 formar equipe → D2 descrever o problema (o quê, onde, quando, quanto) → D3 conter (ação provisória: reversível, com efeito colateral e reversão registrados — ver `00-contencao-incidente.md`) → D4 achar causa-raiz (**origem** e **"por que escapou"**) → D5 escolher ação corretiva e verificar → D6 implementar e validar → D7 prevenir recorrência (padronizar, replicar) → D8 reconhecer a equipe e fechar.
**Mapeia para as fases deste setup:** D2 ≈ Fase 2; D3 ≈ modo Caótico/estabilizar; D4 ≈ Fase 3; D5–D6 ≈ Fases 4–5; D7 ≈ Fase 6.
**Armadilha:** burocratizar um problema pequeno — use só se o impacto justifica o rito.

## PDCA (Planejar–Fazer–Checar–Agir)
**Quando usar:** melhoria contínua de um processo conhecido (domínio Claro/Complicado) ou ciclo curto de ajuste depois de uma solução implantada.
**Como:** Plan (meta + causa-raiz + plano) → Do (executar em pequena escala) → Check (comparar com a meta usando a métrica/baseline) → Act (padronizar se funcionou; senão, novo ciclo).
**Relação com a base:** é o primo do ciclo construir-medir-aprender de [[Lean Startup]]; use PDCA quando o caminho é conhecido e o objetivo é padronizar/otimizar, Lean quando a incerteza é alta.
**Armadilha:** o "Check" sem baseline anterior vira opinião.

## Pareto (80/20)
**Quando usar:** há dados de ocorrência (contagem, tempo, custo) por categoria de causa/defeito e é preciso escolher onde agir primeiro.
**Como:** liste categorias → some a frequência (ou impacto) de cada → ordene do maior ao menor → calcule % acumulado → foque as poucas categorias que somam ~80%.
**Armadilhas:** categorias mal definidas ("outros" gigante); medir frequência quando o que importa é impacto (ou vice-versa); aplicar sem dados (sem dados, use a Árvore de problemas e trate o resultado como hipótese).

## 5W2H (plano de ação)
**Quando usar:** a solução já foi escolhida e precisa virar tarefas com dono e prazo.
**Como:** para cada ação responda: **What** (o quê) · **Why** (por quê/qual causa ataca) · **Where** (onde) · **When** (quando) · **Who** (quem) · **How** (como) · **How much** (quanto custa/esforço).
**Armadilha:** ação sem dono ou sem prazo; ação que não ataca a causa-raiz adotada (ligue cada ação a uma causa).

## FTA (árvore de falhas)
**Quando usar:** um evento indesejado (falha, incidente) pode ser disparado por combinações de condições e você precisa saber quais combinações bastam.
**Como:** coloque o evento no topo → pergunte "que condições imediatas o produzem?" → ligue-as por **E** (todas necessárias) ou **OU** (qualquer uma basta) → desça até causas básicas/mensuráveis → identifique os **conjuntos de corte mínimos** (menores combinações de causas básicas que bastam para o topo; poucas condições ou só OU = maior risco). Em cada **porta E**, pergunte quais **barreiras** impedem a combinação e se estão independentes ou dependem do mesmo componente (modo comum). Cada ramo recebe `[fato]`/`[hipótese]` e o teste que o fecha.
**FTA residual (pós-solução):** repita a árvore com a solução em vigor: que outras portas OU ainda levam ao mesmo topo?
**Armadilha:** confundir E com OU; descer níveis demais sem dado; esquecer causas organizacionais (barreira que depende de procedimento/treinamento). Para problemas sem lógica booleana clara, prefira a Árvore de problemas da base ([[Problem and Solution Trees]]). Primos: FMEA/FHA (do componente para o efeito), em vez de do evento para as causas.

## Análise de mudanças e é × não é (estilo Kepner-Tregoe)
**Quando usar:** algo que funcionava deixou de funcionar, ou duas situações parecidas dão resultados diferentes.
**Como:** (1) liste o que mudou, de qualquer tipo, na janela anterior ao início, com data/hora exata; (2) tabela **é × não é** por onde/quando/quem-qual/quanto: "o que é distintivo no 'é'?" e "que mudança explica **só** essas diferenças?"; (3) compare **com × sem** falha (o caso que sobreviveu); (4) liste as **variáveis confundidas** (coladas na mesma diferença) e o teste que as separa.
**Armadilha:** concluir pela mudança mais recente sem testar; ignorar mudanças "invisíveis" (premissa, volume, ambiente, regra de negócio).

## Análise de barreiras (queijo suíço, Reason)
**Quando usar:** incidente/acidente em sistema com várias defesas (projeto, teste, revisão, alerta, procedimento, treinamento, regulador).
**Como:** liste as barreiras entre o perigo e o dano; para cada uma: existia? funcionou? por que falhou (inexistente, com furo, desligada/contornada, dependia de ação humana não treinada, premissa não revalidada)? Os "furos" que alinham explicam por que o perigo chegou ao dano; **falhas latentes** (decisões de projeto, gestão, incentivos) pesam mais que o erro ativo na ponta. Combine com "por que escapou?" (8D D4).
**Armadilha:** parar na barreira humana ("operador não reagiu") sem perguntar se a premissa foi validada e se a barreira tinha como funcionar.

## Bisseção (delta debugging) e teste reversível de componente
**Quando usar:** o gatilho está num conjunto grande (mudanças, regras, itens de configuração, trechos).
**Como:** divida ao meio, teste cada metade com o critério de falha, repita na metade que falha. Para um componente suspeito: desligue/cubra **de forma reversível** num subconjunto com controle negativo; religar prova o nexo. **Armadilha:** variáveis confundidas entre as metades; testar sem poder reverter.

## Comparação de fontes independentes e checklist de interface
**Quando usar:** dois sistemas/equipes trocam dados (bordo × solo, sensor A × B, planilha × sistema) e há suspeita de erro de interface.
**Como:** compare **duas fontes independentes da mesma grandeza** evento a evento; se divergem por fator constante, investigue **unidade, sinal, referencial, escala, fuso, formato, versão do contrato**; confirme quem é dono da especificação de interface e quem verifica ponta a ponta.

## Outros modelos (leitura adicional, sem roteiro aqui)
STAMP/CAST e AcciMap (acidentes sociotécnicos como falhas de controle e de camadas de gestão); cultura justa/post-mortem sem culpa (aprender sem punir). Se um deles virar recorrente, sugira ingestão de fonte na wiki.
