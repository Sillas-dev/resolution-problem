# Contenção e modo incidente (vale em qualquer fase e domínio)

Fontes: [[Cynefin Framework]] (Caótico: agir → estabilizar → sentir). O restante é **[complementar — fora da base]**: práticas clássicas de gestão de incidentes, 8D (D3 contenção) e análise de barreiras.

## Contenção × solução (não confundir)
| | **Contenção** | **Solução** |
|---|---|---|
| Objetivo | Parar ou limitar o dano **agora**, sem entender a causa | Remover a causa-raiz |
| Natureza | Provisória e **reversível** ("remendo" rotulado) | Permanente, vem da Fase 4 |
| Quando | **Qualquer fase**, se há dano ativo, risco a terceiros ou prazo que não dá para perder | Só a partir da Fase 4 |
| Registro | Seção **Contenção em curso** da sessão (ação, hora, dono, efeito colateral, **critério de retirada**, efetividade) | Seção Fase 4 |

Regras: (1) rotule como `[contenção]`, nunca como solução; (2) toda contenção nasce com **critério de retirada** (o que vamos observar para tirá-la) e **dono**; (3) registre o **efeito colateral** conhecido e como reverter; (4) verifique a efetividade (parou o dano? como sabemos?) e anote no Log com hora; (5) uma contenção que vira definitiva sem passar pela Fase 4 é solução disfarçada: avise.

## Gatilho (pergunta da Fase 1)
"Há exposição ativa enquanto investigamos? Quem pode agir agora, e o que é reversível?" Se SIM → `ps.py set <id> modo=incidente contencao=ativa` e siga abaixo. Isso vale para Caótico **e** para Complicado/Complexo com risco a terceiros ou prazo próximo.

## Intake mínimo (incidente agudo)
Só estas perguntas, nesta ordem (as outras do intake ficam para depois):
1. **Quando começou** (hora exata) e **o que mudou de qualquer tipo** nos 30 min/dias antes (versão, configuração, lote, fornecedor, pessoa, clima, volume)?
2. **Quem/o que é afetado** e quanto (taxa, número, gravidade)?
3. **O que já foi feito** e o que aconteceu?
4. **Quem decide** e quem pode executar a contenção?
5. **O que precisa ser preservado** antes de qualquer reinício/reversão?

## O que pode ser abreviado × o que não pode
- **Pode:** resumo de 3 linhas (vira 1 linha por mudança de estado), barra de progresso, Fase 2 (faça **retroativa**, depois da contenção; registre "Fase 2 retroativa" no Log), ≥5 opções (só na Fase 4), preenchimento do template completo (use só: Resumo, Contenção em curso, Linha do tempo, Evidências a preservar, Log).
- **Não pode:** rótulos `[fato]`/`[hipótese]`, aviso de efeito colateral da contenção, registro com hora no Log/Linha do tempo, critério de retirada, preservação de evidências.
- "Uma pergunta por vez" continua; a pergunta pode ser **uma decisão que abre várias tarefas ou sondas em paralelo** ("você declara incidente e distribui A–D?").

## Papéis e comunicação (equipe, mesmo pequena)
Uma pessoa pode acumular papéis, mas nomeie: **quem decide** (comando), **quem executa** a contenção, **quem escreve** a linha do tempo (escriba), **quem comunica** (interno/externo, cadência definida: "próxima atualização às HH:MM"). Comunicação externa e de segurança passam por quem tem autoridade; se não é o usuário, vai para **Decisões fora da minha esfera** (com recomendação registrada).

## Linha do tempo viva
Tabela `hora · evento · fonte · [fato]/[hipótese]`, no fuso combinado. Comparar o **minuto exato** do início do sintoma com as mudanças da janela é a técnica mais barata para achar o gatilho (ver `03-causa-raiz.md`, "o que mudou").

## Pré-mortem da contenção (antes de executar)
"Se esta contenção falhar ou piorar, como será? O que ela desliga que alguém usa? O caminho até o interruptor **depende do sistema degradado**? Há segundo responsável com acesso?" — **pré-aqueça o acesso** (teste de login/credencial/bypass) em paralelo ao diagnóstico. Prefira contenção que se prova primeiro num subconjunto (uma unidade, um site, um lote) com controle negativo, antes de generalizar.

## Preservação de evidências
Antes de reiniciar, reverter, descartar ou reprocessar: copie logs/estado/amostras/lotes/peças e anote em **Evidências a preservar** (o quê, onde, quem guarda, prazo de perda). Evidência que some com a contenção é a causa-raiz que não volta.

## Saída do modo incidente
Contenção estável → `contencao=concluida` só quando o **critério de retirada** for atendido ou a solução (Fase 4–5) estiver em vigor → Fase 2 retroativa → Fase 3 completa (inclusive "por que escapou?"). Registre no Log cada passo. Se envolver segurança/vida e o usuário sobrepuser um aviso, registre também **aceite de risco: quem, até quando, o que reverte**.
