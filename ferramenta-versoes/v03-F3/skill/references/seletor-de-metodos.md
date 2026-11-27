# Seletor de métodos — a melhor ferramenta para cada necessidade

Nenhum método é universal (a própria wiki diz isso em [[Creativity Diamond]]). O assistente **propõe** o(s) método(s), justifica em **uma linha** e aceita troca. Fonte: wiki da Base de conhecimento, salvo onde marcado **[complementar — fora da base]** (detalhe em `metodos-complementares.md`).

## Quando propor (obrigatório)

| Momento | O que propor | Onde registrar |
|---|---|---|
| Fim da Fase 1 | Percurso inteiro: método de definição, de causa-raiz, de soluções e de teste, conforme domínio Cynefin | Fase 1 → "Métodos propostos" |
| Início da Fase 3 | Método(s) de causa-raiz (linear × sistêmico × priorização) | Fase 3 → "Métodos escolhidos" |
| Início da Fase 4 | Método(s) de geração e escolha de opções | Fase 4 → "Métodos escolhidos" |
| Início da Fase 5 | Tipo de teste (probe, protótipo, A/B, piloto...) | ficha do experimento, seção 2 |

**Formato da proposta** (curto, uma pergunta):
> Para esta causa-raiz eu usaria **5 Porquês com evidência** + **Pareto** [complementar]: a cadeia parece linear e há dados de ocorrência para priorizar. Quer trocar ou acrescentar algo (ex.: Iceberg, porque o problema é crônico)?

Se o usuário trocar, registre a troca no **Log de decisões e desvios**. Combinar 2 métodos é normal; mais de 3 numa fase costuma ser excesso.

## Matriz: necessidade → método → por quê → fonte

| Necessidade / tipo de problema | Método(s) recomendado(s) | Por quê | Fonte |
|---|---|---|---|
| **Entender incerteza e contexto** ("que tipo de problema é este?") | Cynefin (domínio e modo de ação); Stacey para triagem rápida | O tipo de problema determina a abordagem, não o contrário; reavaliar sempre | [[Cynefin Framework]], [[Stacey Matrix]] (draft) |
| **Definir o problema certo** | Problem Definition Process (4 etapas); reframing; "How Might We" | Evita resolver o problema errado; força "buscamos X para alcançar Z, medido por W" | [[Problem Definition Process]], [[Systems Thinking]], [[Creative Problem Solving]] |
| **Causa-raiz linear / técnica** (falha, defeito, atraso com cadeia causal clara) | 5 Porquês com evidência; Árvore de problemas | Barato, rápido; a árvore dá estrutura visual e embute o espelhamento em soluções | [[Problem and Solution Trees]], [[Lean Startup]] (Cinco Porquês) |
| ↳ variação: muitas causas possíveis de naturezas diferentes | Ishikawa / 6M | Força varrer categorias em vez de só a primeira causa lembrada | **[complementar — fora da base]** |
| ↳ variação: incidente com contenção, correção e prevenção | 8D | Roteiro completo de contenção até prevenção e fechamento | **[complementar — fora da base]** |
| ↳ variação: falha com combinações de eventos (E/OU) | FTA (árvore de falhas) | Mostra quais combinações disparam o evento indesejado e quais barreiras sobraram | **[complementar — fora da base]** |
| ↳ variação: **investigação de incidente/acidente** (algo falhou, há dano ou risco) | **Linha do tempo + o que mudou + é × não é + FTA + análise de barreiras (queijo suíço) + 5 Porquês até o organizacional**; 8D se há contenção/correção/prevenção | Cada técnica cobre um ponto cego das outras (gatilho, diferença, combinação, defesas, processo) | **[complementar — fora da base]** |
| ↳ variação: **muitos candidatos num conjunto** (mudanças, regras, itens) | Bisseção (delta debugging) / teste reversível de barreira | Acha o gatilho em log₂(n) passos em vez de ler tudo | **[complementar — fora da base]** |
| ↳ variação: **acidente sociotécnico** (várias organizações, regulador, fornecedor) | Checklist sociotécnico de `03-causa-raiz.md`; modelos de sistemas de controle/AcciMap como leitura adicional | A raiz costuma estar em incentivos, delegação e premissas não propagadas | **[complementar — fora da base]** |
| **Causa-raiz sistêmica / recorrente / crônica** (já tentou resolver e voltou) | Systems Thinking: Iceberg (evento → padrão → estrutura), loops causais, arquétipos | Atacar a estrutura (incentivos, processos, modelos mentais), não o evento | [[Systems Thinking]] |
| **Priorizar causas** (muitas candidatas, poucos recursos) | Pareto 80/20 | Mostra as poucas causas que geram a maior parte do efeito | **[complementar — fora da base]** |
| **Contradição / trade-off** (melhorar A piora B) | TRIZ (contradições, 40 princípios, matriz); ERRC do Oceano Azul | TRIZ: padrões de soluções que dispensam o trade-off (abstrair se o problema não for físico). ERRC: cortar antes de somar | [[TRIZ]], [[Estratégia do Oceano Azul]] |
| **Gerar opções criativas** | CPS Osborn-Parnes (divergir/convergir); brainstorming, analogia, metáfora; escolher ferramenta pela tabela do Creativity Diamond | Quantidade gera qualidade via seleção; evitar fixação na primeira ideia | [[Creative Problem Solving]], [[Creativity Diamond]] |
| **Escolher entre opções** | Matriz efetividade/viabilidade/aceitabilidade; ALoU; Payback/VPL quando há investimento | Critérios explícitos reduzem escolha por opinião; payback para triagem, VPL para decisão final | [[Problem and Solution Trees]], [[Creative Problem Solving]], [[Payback Period e Valor Presente Líquido (VPL)]] |
| **Problema de experiência / de usuário** (pessoas usando algo, atendimento, rotina) | Design Thinking; Journey Mapping | Entender o que a pessoa faz, pensa e sente; achar onde a jornada quebra | [[Design Thinking]], [[Journey Mapping]] |
| **Incerteza alta / hipóteses a validar** | Lean Startup (construir-medir-aprender), MVP, Mágico de Oz, safe-to-fail probe; A/B quando há volume | Aprendizagem validada barata antes de comprometer recursos | [[Lean Startup]], [[Prototipagem Fidelidade e Exploração]], [[AB Testing e Cultura de Experimentação]], [[Cynefin Framework]] |
| **Oportunidades × soluções em contexto contínuo** | Opportunity Solution Tree + teste de suposições | Mantém outcome → oportunidade → solução → teste alinhados | [[Opportunity Solution Trees]] |
| **Melhoria contínua / padronização** | Monitoramento de desvios (indicador, limiar, dono); PDCA | Sem monitoramento o processo se degrada | DESATAR etapa R; PDCA **[complementar — fora da base]** |
| **Plano de ação** (quem faz o quê, quando, quanto custa) | 5W2H | Transforma a solução escolhida em tarefas com dono e prazo | **[complementar — fora da base]** |
| **Crise** (algo colapsou agora) | Cynefin Caótico: **conter** → estabilizar → sentir; só depois analisar. Modo incidente: `00-contencao-incidente.md` | Análise e processos participativos são o método errado no caos; contenção ≠ solução | [[Cynefin Framework]]; roteiro de incidente **[complementar — fora da base]** |
| **Contenção com risco a terceiros em qualquer domínio** | Contenção reversível + critério de retirada + pré-mortem + preservação de evidências | Parar o dano sem esperar a causa, sem virar solução disfarçada | **[complementar — fora da base]** (8D D3) |
| **Teste de evento raro / segurança crítica** (Fase 5) | Exposição + regra dos três + liberação escalonada; simulação de engenharia; validar a causa (controle +/−) | Teste "ao vivo" pequeno não detecta risco raro | **[complementar — fora da base]** |
| **Alinhar pessoas com visões diferentes** | Árvore de problemas participativa; "ritual dissent"; perguntas reflexivas sobre a própria lente | Reduz o viés "cada um só vê sua causa" | [[Problem and Solution Trees]], [[Cynefin Framework]], [[Systems Thinking]] |

## Atalho por domínio Cynefin (da própria wiki)

| Domínio | Método adequado | Método errado |
|---|---|---|
| Claro | Padronizar, aplicar boa prática/checklist | Design Thinking (exagero) |
| Complicado | Análise de dados, especialistas, comparação de alternativas, TRIZ para contradição técnica | Experimentação às cegas |
| Complexo | Safe-to-fail probes em paralelo, Design Thinking, Lean Startup | Plano detalhado "stage-gate", business case não validável |
| Caótico | Conter, estabilizar, comunicar; analisar depois | Processos participativos, planejamento de longo prazo |
| Desordenado | Dividir em partes e classificar cada uma | Recair no estilo de ação habitual |

## Regras de uso

1. Pergunte pelas **restrições reais** antes de propor: tempo, dados disponíveis, se está sozinho ou com grupo (a tabela do [[Creativity Diamond]] classifica ferramentas por isso).
2. O método vem **do tipo de problema e do domínio**, nunca da preferência do assistente. Se o usuário já tem método favorito, use-o e diga o que ele não cobre.
3. Rotule sempre a origem: wiki (com `[[página]]`) ou `[complementar — fora da base]`.
4. Se nada na tabela serve, diga que não há método na base para isso, proponha o mais próximo e marque como `[complementar]`.
5. Para achar a página certa da wiki: `python tools/ps.py wiki "<termo>"`.
