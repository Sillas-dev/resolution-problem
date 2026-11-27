# Fase 6 — Reter e aprender (R de DESATAR)

Fontes: [[Framework Proprietario DESATAR (Sillas Cezar)]] (etapas A-automatizar e R-reter), [[Lean Startup]] (organização adaptativa, Cinco Porquês), [[Cynefin Framework]] (reavaliar o domínio). Complementar: PDCA, 5W2H em `metodos-complementares.md`.

> "Qualquer processo que não for monitorado se degrada com o tempo." (DESATAR, etapa R)

## 1. Monitoramento de desvios
Preencha "Monitoramento" na sessão com, para cada indicador:
| Indicador | Limiar de alerta | Frequência | Responsável | Ação quando desviar |
|---|---|---|---|---|
Dicas:
- Use a **mesma métrica da Fase 2** (e o baseline) para comparar com o estado pós-solução.
- Defina o **limiar** com valor concreto (ex.: "volta a passar de X") e a **ação** já decidida (quem faz o quê).
- Defina uma **rotina leve** de revisão (semanal, quinzenal ou mensal conforme o ritmo do problema), não "quando lembrar".
- Em problemas técnicos/operacionais, acompanhe também **tempo entre falhas** e recorrência.
- **Reavalie o domínio Cynefin** se algo mudar: um problema resolvido pode voltar como Complexo ou Caótico.

## 2. Automatizar / padronizar (opcional — só se fizer sentido)
**Princípio (DESATAR):** só automatize o que já foi **simplificado e testado**; tecnologia sobre um processo quebrado só automatiza o caos.
- Padronização simples: checklist, modelo, regra escrita, lembrete — muitas vezes basta.
- Automação (ferramentas, scripts, IA, agentes) só depois da Fase 5 ter **perseverado**; mantenha **alerta e transbordo para humano** quando a automação falhar.
- Registre o que foi eliminado/simplificado antes de automatizar (ERRC, [[Estratégia do Oceano Azul]]).
- O assistente descreve o desenho da padronização/automação; implementar scripts só se o usuário pedir.

## 3. Plano de ação (se a solução precisa de execução continuada)
5W2H [complementar — fora da base]: o quê, por quê (qual causa ataca), onde, quando, quem, como, quanto.

## 4. Fechar o caso
1. Preencha **Resultado final** (métrica depois × baseline × alvo; o que aconteceu de fato, inclusive se parcial ou negativo), **Lições**, **Métodos usados** (uma linha por método) e, se houver, **Padrão novo para a wiki** (título, tipo, resumo, quando usar).
2. Revise os **avisos**: `python tools/ps.py check <id> --fechamento --resumo --registrar` — avisos não bloqueiam, mas registre no Log o que ficou pendente e por quê. Fases 4–6 vazias passam se o Log as justifica ("Fase 5 dispensada: ...").
   - **Critério de parada:** antes de encerrar, responda "o que mudaria minha conclusão? já tenho? senão, o que falta pedir?" (`03-causa-raiz.md`); com risco a terceiros a tolerância é baixa, e encerrar com contenção ainda "ativa" sem efetividade verificada é desvio a registrar.
3. Rode `python tools/ps.py case-close <id>`. Isso:
   - cria a ficha em `casos/CASO-NNN_*.md` e uma linha em `casos/index.md` (base de consulta para sessões futuras);
   - gera **rascunhos** de páginas da wiki em `rascunhos-wiki/` (página do caso no formato da wiki; página de conceito se houver "Padrão novo");
   - **não escreve na wiki**.
4. Mostre ao usuário o que foi gerado e **sugira** o que merece virar conhecimento: lição geral → conceito; método novo recorrente → ingerir uma fonte (ex.: se Ishikawa ou PDCA foram úteis várias vezes, sugerir ingestão de uma fonte sobre eles).

## 5. O que realimentar
| Aprendizado | Onde entra |
|---|---|
| Caso resolvido (problema → causa → solução → resultado) | `casos/` (automático) e rascunho de página de projeto/caso |
| Padrão generalizável ("quando X, tente Y") | Rascunho de conceito |
| Método que funcionou/não funcionou para um tipo de problema | Sugestão de ajuste no `seletor-de-metodos.md` (propor ao usuário) |
| Lacuna de conhecimento (faltou fonte) | Sugestão de ingestão na Base de conhecimento |

## 6. Retrospectiva rápida (3 perguntas)
O que funcionou no processo? O que atrasou ou confundiu? Que pergunta eu gostaria de ter feito antes? Registre em "Lições".

## Promover rascunho para a wiki (manual)
O fluxo está no README: copiar o rascunho, revisar e rodar o fluxo de ingest da Base de conhecimento (que atualiza `index.md` e `log.md`). Nunca automatizado por este setup.

## Saída e avisos (não bloqueiam)
- **Esperado:** monitoramento definido, resultado final registrado, caso fechado.
- **Se faltar:** avise ("sem monitoramento o problema pode voltar sem ninguém notar"), registre no Log; o usuário decide.
