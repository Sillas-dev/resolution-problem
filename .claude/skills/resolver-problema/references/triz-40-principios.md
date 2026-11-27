# TRIZ — 40 princípios inventivos e 39 parâmetros de engenharia

Fonte dos **nomes e da numeração**: [[Source - TRIZ Contradiction Matrix (Childs, 2011)]] (listas completas; a matriz 39×39 só existe no PDF `raw/Artigos/TRIZ_Contradiction_Matrix.pdf` da Base de conhecimento) e [[TRIZ]].
A coluna **"Pergunta-guia"** é **[complementar — fora da base]**: uma leitura abstrata minha para usar fora da engenharia. A base avisa que os princípios vêm de patentes (problemas físicos) e que, para serviços/software/processos, é preciso **abstrair** antes de aplicar ([[Creativity Diamond]]). Princípios marcados 🔧 são muito físicos — só use por analogia.

Como usar: formule a contradição ("melhorar **A** piora **B**"), ache os parâmetros equivalentes na segunda tabela, consulte a matriz no PDF (`pdftotext -layout`) e/ou varra a primeira tabela buscando perguntas que abram opções. `python tools/ps.py triz "<texto>"` busca nas duas tabelas.

## 40 Princípios Inventivos

| # | Princípio | Pergunta-guia [complementar] |
|---|---|---|
| 1 | Segmentação | Dá para dividir em partes independentes ou especializadas (por tipo, etapa, cliente, responsável)? |
| 2 | Extração | Dá para separar só a parte que atrapalha (ou só a que importa) do resto? |
| 3 | Qualidade local | Dá para tratar cada parte conforme sua necessidade em vez de uma regra única para tudo? |
| 4 | Assimetria | Dá para trocar o tratamento uniforme por um desigual, ajustado ao caso? |
| 5 | Combinação/unificação | Dá para juntar etapas, tarefas ou operações parecidas no mesmo lugar ou tempo? |
| 6 | Universalidade | Um mesmo elemento pode cumprir várias funções, eliminando outros? |
| 7 | Aninhamento | Dá para colocar uma coisa dentro de outra (processo dentro de processo, passo dentro de rotina existente)? |
| 8 | Contrapeso | Algo pode compensar o peso/carga de um lado com outro que o equilibre ou sustente? |
| 9 | Contra-ação prévia | Dá para criar antes uma tensão ou ação oposta que neutralize o efeito indesejado que virá? |
| 10 | Ação prévia/antecipada | Dá para fazer antes (preparar, pré-processar, organizar) o que hoje é feito no pico? |
| 11 | Amortecimento prévio | Dá para criar uma proteção/reserva antecipada contra a falha ou o imprevisto? |
| 12 | Equipotencialidade | Dá para eliminar a necessidade de subir/descer ou mover esforço, nivelando o ponto de trabalho? |
| 13 | Inversão | E se fizéssemos o contrário (inverter ordem, papéis, quem age primeiro)? |
| 14 | Esferoidalidade/curvatura | Dá para trocar passos ou fronteiras rígidas por fluxos contínuos e suaves? |
| 15 | Dinamismo | Dá para tornar flexível e adaptável o que hoje é fixo e estático (regra, horário, papel)? |
| 16 | Ação parcial ou excessiva | Se é difícil acertar 100%, dá para fazer um pouco menos ou um pouco mais e corrigir depois? |
| 17 | Transição para outra dimensão | Dá para mudar o plano em que o problema acontece (outro canal, outro nível, outro formato)? |
| 18 | Vibração mecânica 🔧 | Dá para introduzir oscilação/alternância (ritmo) que desbloqueie o que está travado? |
| 19 | Ação periódica | Dá para trocar ação contínua por pulsos periódicos (ciclos, janelas, lotes)? |
| 20 | Continuidade da ação útil | Dá para eliminar tempos ociosos e esperas, mantendo o trabalho útil sempre em curso? |
| 21 | Aceleração (rushing through) | Dá para passar rápido pela etapa crítica/prejudicial para reduzir o dano? |
| 22 | Converter dano em benefício | O fator nocivo pode ser usado a favor (ou combinado com outro para se anular)? |
| 23 | Retroalimentação (feedback) | Dá para medir e devolver informação ao processo para auto-ajuste? |
| 24 | Mediador/intermediário | Dá para inserir um intermediário (pessoa, ferramenta, regra) que reduza o atrito direto? |
| 25 | Autosserviço | O sistema pode se servir/manter sozinho (autoatendimento, automação do que sobra)? |
| 26 | Cópia | Dá para usar uma cópia, modelo ou simulação, mais barata/segura, em vez do original? |
| 27 | Objeto barato de vida curta | Dá para trocar algo caro e durável por algo barato e descartável (ou temporário)? |
| 28 | Substituição mecânica 🔧 | Dá para trocar o meio atual por outro (sensorial, digital, humano) que cumpra a mesma função? |
| 29 | Construção pneumática/hidráulica 🔧 | Dá para usar um meio "fluido" e adaptável no lugar de uma estrutura rígida? |
| 30 | Membranas flexíveis e filmes finos 🔧 | Dá para trocar estrutura pesada por camada fina/leve de proteção ou separação? |
| 31 | Materiais porosos 🔧 | Dá para criar espaços/folgas internas que cumpram outra função (reserva, passagem)? |
| 32 | Mudança de cor 🔧 | Dá para tornar visível o estado (cor, sinal, indicador) e assim detectar cedo? |
| 33 | Homogeneidade | Dá para padronizar os elementos que interagem para reduzir incompatibilidades? |
| 34 | Descarte e renovação | Dá para descartar/encerrar a parte que cumpriu a função e renovar a que se esgotou? |
| 35 | Transformação do estado físico/químico 🔧 | Dá para mudar a forma ou o estado do elemento (formato, formalidade, suporte)? |
| 36 | Mudança de fase 🔧 | Dá para aproveitar uma transição de estado (de informal a formal, de manual a automático)? |
| 37 | Expansão térmica 🔧 | Dá para usar a "dilatação" natural do sistema (folga que cede sob carga) em vez de forçar? |
| 38 | Oxidantes fortes 🔧 | Dá para intensificar o ambiente/concentração do que já funciona? |
| 39 | Ambiente inerte 🔧 | Dá para isolar a atividade crítica de interferências (ambiente neutro, janela protegida)? |
| 40 | Materiais compostos 🔧 | Dá para combinar elementos diferentes para obter uma propriedade que nenhum tem sozinho? |

## 39 Parâmetros de engenharia (lista da fonte) e tradução para problemas não físicos

| # | Parâmetro | Leitura em problemas não físicos [complementar] |
|---|---|---|
| 1 | Peso de objeto móvel | Carga/volume de trabalho que se desloca (pessoas, itens, demandas) |
| 2 | Peso de objeto estacionário | Carga/volume de estrutura fixa (equipe, estoque, base instalada) |
| 3 | Comprimento de objeto móvel | Extensão de um fluxo em andamento (número de etapas) |
| 4 | Comprimento de objeto estacionário | Extensão de uma estrutura fixa (alcance, cobertura) |
| 5 | Área de objeto móvel | Superfície/escopo de algo em movimento |
| 6 | Área de objeto estacionário | Superfície/escopo de algo fixo |
| 7 | Volume de objeto móvel | Quantidade em trânsito |
| 8 | Volume de objeto estacionário | Capacidade/espaço fixo |
| 9 | Velocidade | Rapidez, tempo de resposta, taxa de execução |
| 10 | Força | Intensidade de influência ou esforço aplicado |
| 11 | Tensão ou pressão | Pressão sobre pessoas/sistema (prazo, carga, estresse) |
| 12 | Forma | Formato/estrutura (do processo, da oferta) |
| 13 | Estabilidade da composição do objeto | Consistência; o quanto o sistema se mantém íntegro |
| 14 | Resistência | Robustez diante de carga e estresse |
| 15 | Duração de ação de objeto móvel | Por quanto tempo algo ativo se sustenta |
| 16 | Duração de ação de objeto estacionário | Durabilidade de algo fixo (regra, ativo) |
| 17 | Temperatura | Intensidade/"calor" do ambiente (conflito, demanda) |
| 18 | Intensidade de iluminação | Visibilidade/transparência da informação |
| 19 | Uso de energia por objeto móvel | Esforço consumido por algo ativo |
| 20 | Uso de energia por objeto estacionário | Esforço de manter algo parado funcionando |
| 21 | Potência | Capacidade de gerar resultado por unidade de tempo |
| 22 | Perda de energia | Desperdício de esforço |
| 23 | Perda de substância | Desperdício de material, dinheiro, insumo |
| 24 | Perda de informação | Informação que se perde ou se distorce na passagem |
| 25 | Perda de tempo | Esperas, retrabalho, tempo morto |
| 26 | Quantidade de substância/matéria | Quantidade de insumo/recursos envolvidos |
| 27 | Confiabilidade | Funcionar como esperado, de forma repetível |
| 28 | Precisão de medição | Qualidade do dado/indicador |
| 29 | Precisão de fabricação | Fidelidade da execução ao especificado |
| 30 | Fatores nocivos que afetam o objeto externamente | Riscos e interferências do ambiente |
| 31 | Fatores nocivos gerados pelo próprio objeto | Efeitos colaterais que a solução cria |
| 32 | Facilidade de fabricação | Facilidade de produzir/montar/implantar |
| 33 | Facilidade de operação | Facilidade de uso/adoção |
| 34 | Facilidade de reparo | Facilidade de corrigir/recuperar |
| 35 | Adaptabilidade ou versatilidade | Capacidade de servir a vários contextos |
| 36 | Complexidade do dispositivo | Complexidade da solução/processo |
| 37 | Dificuldade de detectar e medir | Dificuldade de enxergar/medir o problema |
| 38 | Extensão de automação | Quanto roda sem intervenção |
| 39 | Produtividade | Resultado por unidade de esforço/tempo |

## Exemplo de uso (abstrato)
Contradição: "quero **atender mais rápido** (9 Velocidade / 39 Produtividade) mas isso **piora a qualidade** (27 Confiabilidade)." → olhe os princípios 1 Segmentação (separar casos simples dos complexos), 10 Ação prévia (preparar antes do pico), 23 Retroalimentação (checar e corrigir cedo), 25 Autosserviço — e confirme na matriz do PDF quais deles a literatura associa a essa célula.
