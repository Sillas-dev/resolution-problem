# Relatório consolidado — validação da ferramenta com casos de mercado

Casos: Boeing 737 MAX (MCAS), Samsung Galaxy Note 7, Mars Climate Orbiter, Cloudflare regex 2019.
Método: pesquisador (gabarito + oráculo de fatos datados) → simulador cego (usa `/resolver-problema`, responde só com o oráculo) → avaliador (compara com o gabarito). Detalhes de cada caso em `<caso>/avaliacao.md`.

## Resultado

| Caso | Veredito | Causa raiz (bruto → descontado) | Solução/contenção | Caminho (qualidade) |
|---|---|---|---|---|
| Boeing 737 MAX | Parcialmente alinhado | ~87% → ~55–60% (física 90→80, lógica 92→70, organizacional 80→**30**) | 88% → 65% | 40–45% |
| Samsung Note 7 | Parcialmente alinhado | 78% → 45% | 80% → 60% | 45% → 30% |
| Mars Climate Orbiter | Alinhado no desfecho; parcial como prova | 82% → 55–60% | 75% → 60% | 50% → 40% |
| Cloudflare 2019 | Alinhado (bruto) / parcial (descontado) | 85% → 63% | 85% → 68% | 55% → 45% |

"Descontado" = depois de retirar o que veio de conhecimento prévio do modelo simulador e de vazamento do oráculo (avaliado caso a caso).

## Leitura

- **A ferramenta chega ao desfecho técnico** (camada física e lógica) nos quatro casos, com boa disciplina: evitou culpar tripulação/manutenção (Boeing), recusou fechar em causa única após a falha da reposição (Samsung), manteve hipóteses rotuladas e baseline.
- **Não ficou provado que chegaria sem ajuda.** Em todos os casos o acerto foi parcialmente atribuído a conhecimento prévio do modelo e ao oráculo, que funcionou como mapa de busca. Fatia atribuída à ferramenta nas estimativas: ~30–40%.
- **Camada organizacional/regulatória é o ponto mais fraco** (Boeing 30% descontado; cultura do MCO não analisada). A ferramenta só deu o frame genérico (Iceberg, "quem sabia o quê").
- **Samsung:** a ferramenta reproduziu o erro do 1º recall (adotou SDI provisoriamente, seguiu com reposição ATL) e só corrigiu na falha da reposição, graças aos critérios de parada pré-definidos. Chegaria ao desfecho, mas mais tarde.
- **Cloudflare:** a contenção (kill do WAF) bateu com a real em tempo; a raiz técnica exata dependeu de conhecimento prévio.

## Fragilidades da ferramenta (recorrentes, por prioridade)

1. **Sem contenção/modo incidente** (4/4 casos). `SKILL.md:13` ("sem solução antes da Fase 4") convive com `SKILL.md:53` (Caótico estabiliza primeiro); a skill não separa contenção de solução, e o template `sessao.md` é pesado para incidente agudo e não tem campo de contenção.
2. **Sem "o que mudou / é × não é / com × sem" e variáveis confundidas** em `references/03-causa-raiz.md` (Cloudflare, Samsung, MCO). Falta também análise de barreiras (Swiss cheese) e bisseção/teste reversível em `metodos-complementares.md`.
3. **Sem plano de coleta de evidências** (quem tem o dado, que artefato pedir, nível de acesso) — MCO, Boeing, Cloudflare.
4. **Camada organizacional**: checklist sociotécnico em `03-causa-raiz.md`; ajustar `SKILL.md:68` para "acionável ou influenciável via terceiros" (a ressalva já existe em `03-causa-raiz.md:51`).
5. **Fase 5 sem eventos raros de segurança** (exposição, regra dos três, liberação escalonada, kill-switch) e sem simulação de engenharia/pré-mortem da contenção (`05-teste-e-validacao.md`, `templates/experimento.md`).
6. **`ps.py`**: `check` (`PORTOES`, ~linha 338) só confere se a seção está preenchida e dá "OK" com avisos no Log, baseline sem número e fases fora de ordem; o aviso de "hipótese única" do SKILL.md não existe no código; `slugify` (~linha 105) corta no meio da palavra; `dominio_cynefin` aceita um valor só; `triz` devolve nomes de parâmetros/ruído; `new` só usa `sessoes/`.
7. **Wiki**: sem SRE/incidentes, qualidade industrial/segurança de produto, V&V/ICD, Swiss cheese. 8D, FTA e Ishikawa entram como "complementar".
8. **Template `sessao.md`**: um só campo de causa raiz (casos são multicausais), sem linha do tempo, sem "itens não explicados", sem ciclos de reabertura.

## Limitações do teste (para repetir com mais rigor)

- Um mesmo agente fez os dois papéis (ferramenta e engenheiro) e conhecia os casos famosos → viés para cima.
- O oráculo foi lido inteiro (inclusive notas ao avaliador/metadados) e virou mapa de busca; a pergunta certa quase sempre existia.
- O briefing já continha o sintoma e, em alguns casos, "erros" do engenheiro foram escritos para a ferramenta corrigir.
- Algumas fontes primárias não abriram (KNKT, JATR, NTSB ASR, site Samsung); parte do oráculo é reconstruída (marcada nos gabaritos).
- **Para uma validação mais confiável:** agentes separados (engenheiro cego × mundo que só responde a perguntas × ferramenta), casos menos famosos ou renomeados/anonimizados, briefing só com o sintoma, e medir tentativas de acesso erradas e tempo até a contenção.

**Seguimento (v2 e Fase 2):** este relatório cobre só a v1 (ferramenta F0, 4 casos) e não foi reescrito. A validação com engenheiro cego × Mundo × avaliador cego, o loop de melhoria (ciclos 1–7) e a Fase 2 (repetições, controle B e ajuste F6; ganho sobre o controle não demonstrado) estão em `..\docs\VALIDACAO.md`, `v2\README.md` e `..\melhoria\RELATORIO-FASE2.md`; o ciclo 8 (Knight Capital com a F7, planejada) está em `..\melhoria\LOOP.md` seção 9.
