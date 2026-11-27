"""Testes da CLI tools/ps.py (unittest, stdlib). Rodar: python -m unittest discover -s tests"""
import datetime as dt
import hashlib
import io
import os
import re
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout, redirect_stderr
from unittest import mock
from pathlib import Path

REAL_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REAL_ROOT / "tools"))
import ps  # noqa: E402

HOJE = dt.date(2026, 11, 2)

WIKI_PAGES = {
    "concepts/Cynefin Framework.md": (
        '---\ntitle: "Cynefin Framework"\ntype: concept\ntags: [decision-making, complexity]\n---\n\n'
        "Modelo para diagnosticar o domínio de um problema. Útil antes de buscar a causa raiz.\n"),
    "concepts/TRIZ.md": (
        '---\ntitle: "TRIZ"\ntype: concept\ntags: [triz]\n---\n\n'
        "Metodologia para resolver contradição técnica sem trade-off.\n"),
    "sources/Source - Algo.md": '---\ntitle: "Source - Algo"\ntype: source\n---\n\nOutra coisa.\n',
    "index.md": "---\ntitle: Index\n---\n\nCatálogo.\n",
    "log.md": "---\ntitle: Log\n---\n\ncausa raiz causa raiz causa raiz\n",
}


def snapshot(d: Path) -> dict:
    return {str(p.relative_to(d)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(d.rglob("*")) if p.is_file()}


class Base(unittest.TestCase):
    def setUp(self):
        env = mock.patch.dict(os.environ)
        env.start()
        self.addCleanup(env.stop)
        os.environ.pop("PS_SESSOES_DIR", None)
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.root = self.tmp / "Resolucao"
        shutil.copytree(REAL_ROOT / "templates", self.root / "templates")
        shutil.copytree(REAL_ROOT / ".claude", self.root / ".claude")
        for d in ("sessoes", "casos", "rascunhos-wiki"):
            (self.root / d).mkdir()
        shutil.copy(REAL_ROOT / "casos" / "index.md", self.root / "casos" / "index.md")
        self.wiki = self.tmp / "Base de conhecimento" / "wiki"
        for rel, txt in WIKI_PAGES.items():
            p = self.wiki / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(txt, encoding="utf-8")
        self.cfg = ps.Cfg(root=self.root, wiki=self.wiki)

    def nova(self, titulo="Entregas atrasam toda sexta"):
        return ps.new_session(self.cfg, titulo, HOJE)

    @staticmethod
    def linha(txt: str, heading: str, celulas: list) -> str:
        """Preenche a primeira linha de tabela em branco abaixo de `heading`."""
        i = txt.index(heading)
        m = re.compile(r"^\|(?:[ \t]*\|)+[ \t]*$", re.M).search(txt, i)
        assert m, heading
        return txt[:m.start()] + "| " + " | ".join(celulas) + " |" + txt[m.end():]

    @staticmethod
    def put(txt: str, heading: str, conteudo: str) -> str:
        """Insere conteúdo logo abaixo de um heading (linha exata) da sessão."""
        assert heading in txt, heading
        return txt.replace(heading + "\n", heading + "\n" + conteudo + "\n", 1)

    def preencher(self, path: Path, padrao=True) -> None:
        t = path.read_text(encoding="utf-8")
        t = self.put(t, "## Resumo bruto do problema", "As entregas atrasam toda sexta-feira.")
        t = self.put(t, "## Fase 1 — Classificação (D)", "- Domínio Cynefin (geral): Complicado\n- Modo de ação decorrente: analisar")
        t = self.put(t, "### Declaração de necessidade", "Buscamos entregar até quinta, medido por % no prazo.")
        t = self.put(t, "### Métrica e baseline", "% no prazo hoje: 55%.")
        t = self.linha(t, "### Hipóteses de causa",
                       ["H1 pedidos urgentes", "atrasos na quinta", "atrasos sem urgência", "olhar o quadro",
                        "líder de entregas", "interno/1 dia", "A", "confirmada"])
        t = self.linha(t, "### Hipóteses de causa",
                       ["H2 falta de gente", "fila parada", "equipe ociosa", "contar horas", "RH", "interno/1 dia", "B", "refutada"])
        t = self.put(t, "### Itens não explicados", "Nenhum, porque todo atraso tem um pedido urgente na quinta.")
        t = self.put(t, "### Causa-raiz adotada", "Pedidos urgentes entram na quinta sem triagem. [fato]")
        t = self.linha(t, "### Causa-raiz adotada", ["Lógica/processo", "sem triagem na entrada", "[fato]", "quadro de entregas"])
        t = self.linha(t, "### Causa-raiz adotada", ["Organizacional", "meta premia urgência", "[hipótese]", "entrevistar gestor"])
        t = self.put(t, "### Artefato discriminante e plano de coleta",
                     "- Artefato discriminante: quadro de entregas (data do pedido x data da entrega)\n"
                     "- Já existe e posso pedir de graça: histórico do quadro")
        t = self.put(t, "### Critério de encerramento da investigação",
                     "- O que mudaria minha conclusão?: atrasos sem pedido urgente\n"
                     "- Já tenho essa evidência? (sim/não): sim")
        t = self.put(t, '### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")',
                     "- Triagem na terça\n- Congelar escopo na quarta\n- Reforçar equipe\n"
                     "- Eliminar a entrega de sexta\n- Não fazer nada")
        t = self.put(t, "### Solução(ões) escolhida(s)", "Triagem na terça e janela de congelamento.")
        t = self.put(t, "### Experimentos", "Piloto de 3 semanas.")
        t = self.put(t, "### Resultados", "% no prazo foi para 85%.")
        t = self.put(t, "### Decisão (perseverar / pivotar / parar)", "Perseverar.")
        t = self.put(t, "### Monitoramento", "% no prazo semanal; alerta < 75%.")
        t = self.put(t, "### Resultado final", "85% no prazo (baseline 55%).")
        t = self.put(t, "### Lições", "Triagem barata resolve mais que reforço de equipe.")
        t = self.put(t, "### Métodos usados", "- Cynefin — classificar\n- 5 Porquês com evidência\n- Pareto [complementar — fora da base]")
        if padrao:
            t = t.replace("- Título do conceito:\n", "- Título do conceito: Congelamento de escopo semanal\n", 1)
            t = t.replace("- Resumo:\n", "- Resumo: Fechar a entrada de demandas num dia fixo reduz urgências de última hora.\n", 1)
            t = t.replace("- Quando usar:\n", "- Quando usar: entregas semanais com pedidos tardios.\n", 1)
        path.write_text(t, encoding="utf-8")
        ps.set_fields(self.cfg, "2026-11-02-001", ["fase=6", "dominio_cynefin=Complicado", "tags=entregas,processo"])


class TestTexto(unittest.TestCase):
    def test_fold_preserva_comprimento(self):
        s = "Ação Prévia — Contradição ÇÃO"
        self.assertEqual(len(ps.fold(s)), len(s))
        self.assertEqual(ps.fold("Contradição"), "contradicao")

    def test_slug(self):
        self.assertEqual(ps.slugify("Entregas: atrasam toda sexta!"), "entregas-atrasam-toda-sexta")

    def test_slug_nao_corta_no_meio_da_palavra(self):
        s = ps.slugify("Mars Climate Orbiter perdido na órbita de Marte por erro de unidades")
        self.assertLessEqual(len(s), 50)
        self.assertEqual(s, "mars-climate-orbiter-perdido-na-orbita-de-marte")
        self.assertNotIn("--", s)
        # fronteira exata e palavra única gigante
        self.assertEqual(ps.slugify("aaaa bbbb", maxlen=4), "aaaa")
        self.assertEqual(ps.slugify("x" * 80), "x" * 50)
        self.assertEqual(ps.slugify("!!!"), "sem-titulo")

    def test_frase(self):
        self.assertEqual(ps.frase("Primeira ideia (a; b). Segunda ideia.", 100), "Primeira ideia (a; b).")
        self.assertEqual(ps.frase("sem ponto final", 100), "sem ponto final.")
        longa = ps.frase("palavra " * 40, 30)
        self.assertTrue(longa.endswith("palavra…"), longa)

    def test_clean_remove_placeholders(self):
        t = "<!-- x -->\n- Quem:\n- Onde: casa\n| a | b |\n|---|---|\n|  |  |\n"
        self.assertEqual(ps.clean(t), "- Onde: casa")
        self.assertFalse(ps.is_filled("<!-- só comentário -->\n- Rótulo:\n"))
        self.assertTrue(ps.is_filled("| a | b |\n|---|---|\n| x | y |\n"))


class TestSessoes(Base):
    def test_new_ids_e_frontmatter(self):
        p1 = self.nova()
        p2 = self.nova('Problema com "aspas"')
        self.assertEqual(p1.name, "2026-11-02_001_entregas-atrasam-toda-sexta.md")
        self.assertTrue(p2.name.startswith("2026-11-02_002_"))
        fm, _ = ps.split_fm(p2.read_text(encoding="utf-8"))
        self.assertEqual(fm["id"], "2026-11-02-002")
        self.assertEqual(fm["titulo"], 'Problema com "aspas"')
        self.assertEqual((fm["fase"], fm["status"], fm["tags"]), ("0", "aberta", []))

    def test_list_e_find(self):
        self.nova()
        rows = ps.list_sessions(self.cfg)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["id"], "2026-11-02-001")
        for ident in ("2026-11-02-001", "2026-11-02_001", "2026-11-02_001_entregas"):
            self.assertEqual(ps.find_session(self.cfg, ident).name[:14], "2026-11-02_001")
        with self.assertRaises(ps.PsError):
            ps.find_session(self.cfg, "2099-01-01-001")

    def test_set_validacoes(self):
        self.nova()
        ps.set_fields(self.cfg, "2026-11-02-001", ["fase=3", "status=em-teste", "dominio_cynefin=Complexo", "tags=a, b"])
        fm, _ = ps.split_fm(ps.find_session(self.cfg, "2026-11-02-001").read_text(encoding="utf-8"))
        self.assertEqual((fm["fase"], fm["status"], fm["dominio_cynefin"], fm["tags"]),
                         ("3", "em-teste", "Complexo", ["a", "b"]))
        for ruim in (["fase=9"], ["status=x"], ["titulo=x"], ["fase"], ["dominio_cynefin=foo"],
                     ["modo=x"], ["contencao=talvez"]):
            with self.assertRaises(ps.PsError):
                ps.set_fields(self.cfg, "2026-11-02-001", ruim)

    def test_dominio_composto(self):
        self.nova()
        sid = "2026-11-02-001"
        casos = {"complicado,caotico": "Complicado,Caótico", "complexo>complicado": "Complexo>Complicado",
                 "Caótico -> Complicado": "Caótico -> Complicado", "claro/complexo": "Claro/Complexo",
                 "DESORDENADO": "Desordenado"}
        for entrada, esperado in casos.items():
            ps.set_fields(self.cfg, sid, [f"dominio_cynefin={entrada}"])
            fm, _ = ps.split_fm(ps.find_session(self.cfg, sid).read_text(encoding="utf-8"))
            self.assertEqual(fm["dominio_cynefin"], esperado, entrada)
        with self.assertRaises(ps.PsError) as cm:
            ps.set_fields(self.cfg, sid, ["dominio_cynefin=complicado,misto"])
        self.assertIn("misto", str(cm.exception))

    def test_modo_e_contencao(self):
        self.nova()
        ps.set_fields(self.cfg, "2026-11-02-001", ["modo=incidente", "contencao=ativa"])
        fm, _ = ps.split_fm(ps.find_session(self.cfg, "2026-11-02-001").read_text(encoding="utf-8"))
        self.assertEqual((fm["modo"], fm["contencao"]), ("incidente", "ativa"))
        ps.set_fields(self.cfg, "2026-11-02-001", ["contencao=concluída"])
        fm, _ = ps.split_fm(ps.find_session(self.cfg, "2026-11-02-001").read_text(encoding="utf-8"))
        self.assertEqual(fm["contencao"], "concluida")

    def test_new_em_diretorio_alternativo(self):
        alt = self.tmp / "simulacao"
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(ps.main(["new", "Teste isolado", "--dir", str(alt)], self.cfg), 0)
        self.assertEqual(len(list(alt.glob("*.md"))), 1)
        self.assertEqual(list((self.root / "sessoes").glob("*.md")), [], "não pode poluir sessoes/")
        # flag antes do subcomando, e demais comandos enxergam a pasta alternativa
        o2 = io.StringIO()
        with redirect_stdout(o2):
            self.assertEqual(ps.main(["--dir", str(alt), "list"], ps.Cfg(root=self.root, wiki=self.wiki)), 0)
        self.assertIn("Teste isolado", o2.getvalue())

    def test_new_via_variavel_de_ambiente(self):
        alt = self.tmp / "via-env"
        os.environ["PS_SESSOES_DIR"] = str(alt)
        cfg = ps.Cfg(root=self.root, wiki=self.wiki)
        ps.new_session(cfg, "Pelo ambiente", HOJE)
        self.assertEqual(len(list(alt.glob("*.md"))), 1)
        self.assertEqual(list((self.root / "sessoes").glob("*.md")), [])
        self.assertEqual(ps.list_sessions(cfg)[0]["titulo"], "Pelo ambiente")


class TestAvisos(Base):
    def test_avisos_nao_bloqueiam_e_somem_ao_preencher(self):
        p = self.nova()
        self.assertEqual(ps.check_session(self.cfg, "2026-11-02-001")[0][:13], "AVISO Fase 0:")
        ps.set_fields(self.cfg, "2026-11-02-001", ["fase=3"])
        avisos = ps.check_session(self.cfg, "2026-11-02-001")
        self.assertTrue(any("Fase 1" in a for a in avisos))
        self.assertTrue(any("Fase 3" in a for a in avisos))
        self.assertFalse(any("Fase 5" in a for a in avisos), "só avisa até a fase atual")
        self.assertTrue(all("Risco de seguir assim" in a for a in avisos))
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(ps.main(["check", "2026-11-02-001"], self.cfg), 0)
        self.assertIn("AVISO", out.getvalue())
        self.preencher(p)
        self.assertEqual(ps.check_session(self.cfg, "2026-11-02-001"), [])


class TestBuscas(Base):
    def test_wiki_sem_acento_e_ranking(self):
        r = ps.search_wiki(self.cfg, "CAUSA RAIZ")
        self.assertEqual(r[0]["link"], "Cynefin Framework")
        self.assertNotIn("log", [x["link"] for x in r], "log.md é ruído e fica fora")
        r = ps.search_wiki(self.cfg, "contradicao")
        self.assertEqual(r[0]["link"], "TRIZ")
        self.assertIn("contradição", r[0]["trecho"])
        self.assertEqual(ps.search_wiki(self.cfg, "xyzzyplugh"), [])
        with self.assertRaises(ps.PsError):
            ps.search_wiki(self.cfg, "a b")

    def test_wiki_ausente(self):
        with self.assertRaises(ps.PsError):
            ps.search_wiki(ps.Cfg(root=self.root, wiki=self.tmp / "nada"), "triz")

    def test_triz(self):
        achados = ps.search_triz(self.cfg, "velocidade peso")
        self.assertTrue(any("Velocidade" in a for a in achados))
        self.assertTrue(any("Peso" in a for a in achados))
        self.assertTrue(any("Segmentação" in a for a in ps.search_triz(self.cfg, "dividir partes")))

    def test_triz_sinonimos_devolvem_nome_e_descricao(self):
        for consulta in ("redundância sensor duplicado", "backup", "segurança", "tolerância a falhas"):
            achados = ps.search_triz(self.cfg, consulta)
            self.assertTrue(achados, consulta)
            self.assertTrue(achados[0].startswith("Princípio 11 — Amortecimento prévio:"), (consulta, achados[0]))
            self.assertIn("proteção/reserva", achados[0])
        self.assertTrue(any(a.startswith("Princípio 33 — Homogeneidade") for a in ps.search_triz(self.cfg, "padronizar unidade")))
        self.assertTrue(any(a.startswith("Parâmetro 27 — Confiabilidade") for a in ps.search_triz(self.cfg, "rigor versus prazo")))

    def test_triz_sem_resultado_mostra_pontos_de_partida(self):
        self.assertEqual(ps.search_triz(self.cfg, "xyzzyplugh"), [])
        out = io.StringIO()
        with redirect_stdout(out):
            ps.main(["triz", "xyzzyplugh"], self.cfg)
        self.assertIn("Nenhum princípio/parâmetro bate", out.getvalue())
        self.assertIn("Princípio 23 — Retroalimentação", out.getvalue())

    def test_casos_vazio(self):
        self.assertEqual(ps.search_casos(self.cfg, "entregas"), [])
        out = io.StringIO()
        with redirect_stdout(out):
            ps.main(["casos", "entregas"], self.cfg)
        self.assertIn("Ainda não há casos", out.getvalue())


class TestFechamentoDeCaso(Base):
    def fechar(self, padrao=True):
        p = self.nova()
        self.preencher(p, padrao)
        antes = snapshot(self.wiki)
        res = ps.case_close(self.cfg, "2026-11-02-001", HOJE)
        self.assertEqual(antes, snapshot(self.wiki), "case-close NUNCA pode escrever na wiki")
        return p, res

    def test_ficha_indice_e_sessao(self):
        p, res = self.fechar()
        self.assertEqual(res["caso_id"], "CASO-001")
        self.assertEqual(res["avisos"], [])
        caso = res["caso"].read_text(encoding="utf-8")
        self.assertIn("Pedidos urgentes entram na quinta sem triagem.", caso)
        self.assertIn("85% no prazo", caso)
        idx = (self.root / "casos" / "index.md").read_text(encoding="utf-8")
        self.assertRegex(idx, r"\| CASO-001 \| 2026-11-02 \| Entregas atrasam toda sexta \| Complicado \|")
        fm, _ = ps.split_fm(p.read_text(encoding="utf-8"))
        self.assertEqual((fm["status"], fm["fase"], fm["caso"]), ("encerrada", "6", "CASO-001"))
        with self.assertRaises(ps.PsError):
            ps.case_close(self.cfg, "2026-11-02-001", HOJE)
        self.assertTrue(ps.search_casos(self.cfg, "triagem quinta"))

    def test_rascunhos_formato_wiki(self):
        _, res = self.fechar()
        self.assertEqual(len(res["rascunhos"]), 2)
        for r in res["rascunhos"]:
            self.assertEqual(r.parent, self.root / "rascunhos-wiki")
        proj = next(r for r in res["rascunhos"] if r.name.startswith("Caso - "))
        fm, corpo = ps.split_fm(proj.read_text(encoding="utf-8"))
        for campo in ("title", "type", "page_type", "project", "tags", "status", "created", "updated", "sources"):
            self.assertIn(campo, fm)
        self.assertEqual((fm["type"], fm["status"], fm["created"]), ("project", "draft", "2026-11-02"))
        self.assertIn("project: entregas-atrasam-toda-sexta", proj.read_text(encoding="utf-8"))
        self.assertIn("[[Cynefin Framework]]", corpo)
        self.assertIn("[[Problem and Solution Trees]]", corpo)
        self.assertIn("## Causa-raiz", corpo)
        primeiro = corpo.strip().split("\n\n")[0]
        self.assertTrue(primeiro.startswith("Caso de resolução de problemas (domínio Cynefin: Complicado)"))
        conc = next(r for r in res["rascunhos"] if not r.name.startswith("Caso - "))
        fmc, corpoc = ps.split_fm(conc.read_text(encoding="utf-8"))
        self.assertEqual((fmc["type"], fmc["status"], fmc["title"]), ("concept", "draft", "Congelamento de escopo semanal"))
        self.assertIn("[[Caso - Entregas atrasam toda sexta]]", corpoc)

    def test_sem_padrao_novo_nao_gera_conceito(self):
        _, res = self.fechar(padrao=False)
        self.assertEqual(len(res["rascunhos"]), 1)

    def test_fechar_com_avisos_nao_bloqueia(self):
        self.nova()
        res = ps.case_close(self.cfg, "2026-11-02-001", HOJE)
        self.assertTrue(res["avisos"])
        self.assertIn(ps.SEM_REGISTRO, res["caso"].read_text(encoding="utf-8"))
        self.assertEqual(len(res["rascunhos"]), 1)

    def test_numeracao_sequencial_de_casos(self):
        self.nova("Primeiro"); self.nova("Segundo")
        self.assertEqual(ps.case_close(self.cfg, "2026-11-02-001", HOJE)["caso_id"], "CASO-001")
        self.assertEqual(ps.case_close(self.cfg, "2026-11-02-002", HOJE)["caso_id"], "CASO-002")
        idx = (self.root / "casos" / "index.md").read_text(encoding="utf-8")
        self.assertEqual(len(re.findall(r"^\| CASO-", idx, re.M)), 2)

    def test_export(self):
        self.preencher(self.nova())
        txt = ps.export_session(self.cfg, "2026-11-02-001")
        self.assertIn("Resumo executivo", txt)
        self.assertIn("85% no prazo", txt)


class TestRegrasDoCheck(Base):
    """Regras reais do `check`: cada uma devolve AVISO (nunca bloqueia) e some ao ser atendida."""
    SID = "2026-11-02-001"

    def completa(self):
        p = self.nova()
        self.preencher(p)
        return p

    def avisos(self):
        return ps.check_session(self.cfg, self.SID)

    def tem(self, trecho):
        return [a for a in self.avisos() if trecho in a]

    def editar(self, p, old, new):
        t = p.read_text(encoding="utf-8")
        self.assertIn(old, t, old)
        p.write_text(t.replace(old, new, 1), encoding="utf-8")

    def test_sessao_conforme_nao_tem_avisos(self):
        self.completa()
        self.assertEqual(self.avisos(), [])

    def test_baseline_sem_numero(self):
        p = self.completa()
        self.editar(p, "% no prazo hoje: 55%.", "o prazo está ruim")
        self.assertTrue(self.tem("sem valor numérico"))
        self.editar(p, "o prazo está ruim", "Esperávamos entregar na quinta; aconteceu entrega na sexta.")
        self.assertFalse(self.tem("sem valor numérico"), "variante de investigação é aceita")

    def test_hipotese_unica(self):
        p = self.completa()
        self.assertFalse(self.tem("Só 1 hipótese"))
        t = p.read_text(encoding="utf-8")
        linha = next(ln for ln in t.splitlines() if ln.startswith("| H2 falta de gente"))
        p.write_text(t.replace(linha, "|  |  |  |  |  |  |  |  |"), encoding="utf-8")
        self.assertTrue(self.tem("Só 1 hipótese"))

    def test_hipotese_sem_refutaria(self):
        p = self.completa()
        self.editar(p, "| H2 falta de gente | fila parada | equipe ociosa |", "| H2 falta de gente | fila parada |  |")
        self.assertTrue(self.tem("sem 'o que refutaria'"))

    def test_causa_sem_fato(self):
        p = self.completa()
        t = p.read_text(encoding="utf-8").replace("[fato]", "[hipótese]")
        p.write_text(t, encoding="utf-8")
        self.assertTrue(self.tem("sem nenhum elo [fato]"))

    def test_causa_unica_sem_camadas(self):
        p = self.completa()
        self.assertFalse(self.tem("única/sem camadas"))
        t = p.read_text(encoding="utf-8")
        for ln in [l for l in t.splitlines() if l.startswith(("| Lógica/processo", "| Organizacional"))]:
            t = t.replace(ln, "|  |  |  |  |")
        p.write_text(t, encoding="utf-8")
        self.assertTrue(self.tem("única/sem camadas"), "texto livre sem tabela por camada")
        self.editar(p, "- Causa única justificada:", "- Causa única justificada: problema simples, um só gatilho")
        self.assertFalse(self.tem("única/sem camadas"), "exceção declarada")

    def test_camadas_repetidas_nao_contam_como_duas(self):
        p = self.completa()
        self.editar(p, "| Organizacional | meta premia urgência |", "| Lógica/projeto | meta premia urgência |")
        self.assertTrue(self.tem("única/sem camadas"))

    def test_itens_nao_explicados_vazios(self):
        p = self.completa()
        self.editar(p, "Nenhum, porque todo atraso tem um pedido urgente na quinta.\n", "")
        self.assertTrue(self.tem("'Itens não explicados' vazio"))

    def test_pendencias_do_log_contam(self):
        p = self.completa()
        self.assertEqual(self.avisos(), [])
        t = p.read_text(encoding="utf-8")
        t = self.put(t, "## Log de decisões e desvios", "- 2026-11-02 · fase 2 · ⚠ baseline estimado sem fonte\n- pendente: ouvir o gestor")
        p.write_text(t, encoding="utf-8")
        log = self.tem("AVISO Log")
        self.assertEqual(len(log), 2, self.avisos())
        self.editar(p, "baseline estimado sem fonte", "baseline estimado sem fonte · decisão: seguir e medir depois")
        self.editar(p, "- pendente: ouvir o gestor", "- pendente: ouvir o gestor (resolvido em 03/11)")
        self.assertEqual(self.tem("AVISO Log"), [])

    def test_check_cli_nao_diz_ok_com_pendencia_no_log(self):
        p = self.completa()
        p.write_text(self.put(p.read_text(encoding="utf-8"), "## Log de decisões e desvios",
                              "- aviso: dados incompletos"), encoding="utf-8")
        out = io.StringIO()
        with redirect_stdout(out):
            ps.main(["check", self.SID], self.cfg)
        self.assertIn("AVISO Log", out.getvalue())
        self.assertNotIn("OK: nenhum aviso", out.getvalue())

    def test_contencao_sem_criterio_de_retirada(self):
        p = self.nova()
        self.assertEqual(self.avisos()[0][:13], "AVISO Fase 0:")
        self.assertFalse(self.tem("sem critério de retirada"))
        t = Base.linha(p.read_text(encoding="utf-8"), "## Contenção em curso",
                       ["Desligar o módulo X", "14:05", "SRE", "perde recurso Y", "", ""])
        p.write_text(t, encoding="utf-8")
        self.assertTrue(self.tem("sem critério de retirada"))
        self.editar(p, "| Desligar o módulo X | 14:05 | SRE | perde recurso Y |  |  |",
                    "| Desligar o módulo X | 14:05 | SRE | perde recurso Y | 30 min sem erro | sim |")
        self.assertFalse(self.tem("sem critério de retirada"))

    def test_contencao_ativa_sem_registro(self):
        self.nova()
        ps.set_fields(self.cfg, self.SID, ["modo=incidente", "contencao=ativa"])
        self.assertTrue(self.tem("contencao=ativa mas a seção 'Contenção em curso' está vazia"))

    def test_fases_fora_de_ordem(self):
        p = self.completa()
        ps.set_fields(self.cfg, self.SID, ["fase=3"])
        self.assertTrue(self.tem("Ordem das fases"))
        t = Base.linha(p.read_text(encoding="utf-8"), "## Ciclos de reabertura",
                       ["2026-11-03", "6 → 3", "teste falhou", "nova hipótese"])
        p.write_text(t, encoding="utf-8")
        self.assertFalse(self.tem("Ordem das fases"), "volta de fase registrada em Ciclos de reabertura")

    def test_lacuna_de_fases_e_salto_registrado(self):
        p = self.nova()
        ps.set_fields(self.cfg, self.SID, ["fase=2", "dominio_cynefin=Caótico"])
        p.write_text(self.put(p.read_text(encoding="utf-8"), "### Experimentos", "Sonda em um site."), encoding="utf-8")
        aviso = self.tem("Ordem das fases")
        self.assertTrue(aviso)
        self.assertIn("fases vazias no meio: 3, 4", aviso[0])
        p.write_text(self.put(p.read_text(encoding="utf-8"), "## Log de decisões e desvios",
                              "- 14:30 · Fase 3 e Fase 4 puladas por urgência · decisão: seguir"), encoding="utf-8")
        self.assertNotIn("fases vazias", self.tem("Ordem das fases")[0])
        ps.set_fields(self.cfg, self.SID, ["fase=5"])
        self.assertEqual(self.tem("Ordem das fases"), [])


class TestRegrasRodada2(Base):
    """Avisos da rodada pós-v2: contenção interina, artefato discriminante, pedidos, escalonamento, fechamento."""
    SID = "2026-11-02-001"
    VAZIA9 = "|  |  |  |  |  |  |  |  |  |"

    def completa(self):
        p = self.nova()
        self.preencher(p)
        return p

    def avisos(self, **kw):
        return ps.check_session(self.cfg, self.SID, **kw)

    def tem(self, trecho, **kw):
        return [a for a in self.avisos(**kw) if trecho in a]

    def editar(self, p, old, new):
        t = p.read_text(encoding="utf-8")
        self.assertIn(old, t, old)
        p.write_text(t.replace(old, new, 1), encoding="utf-8")

    def pedidos(self, p, *linhas):
        """Substitui a linha em branco da tabela 'Pedidos e log de consultas' por várias linhas."""
        t = p.read_text(encoding="utf-8")
        i = t.index("### Pedidos e log de consultas")
        j = t.index(self.VAZIA9, i)
        corpo = "\n".join("| " + " | ".join(l) + " |" for l in linhas)
        p.write_text(t[:j] + corpo + t[j + len(self.VAZIA9):], encoding="utf-8")

    # --- incidente: contenção interina e pré-mortem
    def test_incidente_sem_contencao_interina(self):
        p = self.nova()
        ps.set_fields(self.cfg, self.SID, ["modo=incidente", "fase=1", "dominio_cynefin=Caótico"])
        self.assertTrue(self.tem("sem contenção interina registrada"))
        t = Base.linha(p.read_text(encoding="utf-8"), "## Contenção em curso",
                       ["Bloquear o equipamento", "14:05", "chefe de plantão", "perde uso", "causa corrigida e verificada", "", ""])
        p.write_text(t, encoding="utf-8")
        self.assertFalse(self.tem("sem contenção interina registrada"))
        self.assertTrue(self.tem("sem 'pode agravar?'"))
        self.editar(p, "| causa corrigida e verificada |  |  |",
                    "| causa corrigida e verificada | sim | não agrava; teste só com aprovação da segurança |")
        self.assertFalse(self.tem("sem 'pode agravar?'"))

    def test_projeto_nao_exige_contencao_nem_pode_agravar(self):
        self.nova()
        ps.set_fields(self.cfg, self.SID, ["fase=1", "dominio_cynefin=Complicado"])
        self.assertFalse(self.tem("contenção interina"))
        self.assertFalse(self.tem("pode agravar"))

    def test_baseline_nao_e_cobrado_em_incidente(self):
        self.nova()
        ps.set_fields(self.cfg, self.SID, ["fase=2", "dominio_cynefin=Caótico"])
        self.assertTrue(self.tem("Métrica e baseline vazios"))
        ps.set_fields(self.cfg, self.SID, ["modo=incidente"])
        self.assertFalse(self.tem("Métrica e baseline"))

    def test_escalonamento_vazio_em_incidente(self):
        p = self.completa()
        self.assertFalse(self.tem("Decisões fora da minha esfera"), "projeto não exige")
        ps.set_fields(self.cfg, self.SID, ["modo=incidente"])
        self.assertTrue(self.tem("'Decisões fora da minha esfera' vazia"))
        t = Base.linha(p.read_text(encoding="utf-8"), "## Decisões fora da minha esfera",
                       ["Avisar o regulador", "diretoria", "avisar hoje", "relato de 2 sites", "pendente de decisão"])
        p.write_text(t, encoding="utf-8")
        self.assertFalse(self.tem("'Decisões fora da minha esfera' vazia"))

    # --- hipótese: artefato discriminante e pedidos
    def test_hipotese_sem_artefato_discriminante(self):
        p = self.completa()
        self.assertFalse(self.tem("artefato discriminante"))
        self.editar(p, "- Artefato discriminante: quadro de entregas (data do pedido x data da entrega)\n", "")
        self.assertTrue(self.tem("sem 'artefato discriminante'"))

    def test_pedido_sem_hipotese_e_formal_sem_existe(self):
        p = self.completa()
        self.pedidos(p, ["1", "log do quadro", "interno · e-mail", "", "1 dia", "sim", "recebido", "sim", ""],
                     ["1", "ata da reunião", "formal · ofício", "H1", "15 dias", "", "", "", ""])
        self.assertTrue(self.tem("sem a 'hipótese que discrimina'"))
        self.assertTrue(self.tem("FORMAL sem 'existe?"))

    def test_pedidos_ok_nao_geram_aviso(self):
        p = self.completa()
        self.pedidos(p, ["1", "log do quadro", "interno · e-mail", "H1", "1 dia", "existe", "recebido", "sim", ""])
        for chave in ("hipótese que discrimina", "FORMAL sem", "Rodada com mais", "aprendizado", "pedidos seguidos"):
            self.assertFalse(self.tem(chave), chave)

    def test_limite_de_pedidos_por_rodada(self):
        p = self.completa()
        self.pedidos(p, *[["2", f"pedido {i}", "interno", "H1", "1 dia", "existe", "ok", "sim", ""] for i in range(6)])
        self.assertTrue(self.tem("Rodada com mais de 5 pedidos"))

    def test_pedido_errado_vira_aprendizado(self):
        p = self.completa()
        self.pedidos(p, ["1", "memória de cálculo", "interno", "H1", "3 dias", "existe", "sem dado (destinatário errado)", "não", ""])
        self.assertTrue(self.tem("sem 'aprendizado'"))
        self.editar(p, "| não |  |", "| não | pedi à área errada; o registro está com a manutenção |")
        self.assertFalse(self.tem("sem 'aprendizado'"))

    def test_pedidos_sem_mudar_ranking_exigem_o_que_ja_existe(self):
        p = self.completa()
        self.editar(p, "- Já existe e posso pedir de graça: histórico do quadro\n", "")
        self.pedidos(p, *[["1", f"ensaio {i}", "interno", "H1", "2 dias", "existe", "inconclusivo", "não", "ajustei"] for i in range(4)])
        self.assertTrue(self.tem("4+ pedidos seguidos sem mudar o ranking"))
        t = p.read_text(encoding="utf-8").replace("- Artefato discriminante: quadro",
                                                  "- Já existe e posso pedir de graça: histórico do quadro\n- Artefato discriminante: quadro", 1)
        p.write_text(t, encoding="utf-8")
        self.assertFalse(self.tem("4+ pedidos seguidos"))

    def test_ranking_n_a_nao_conta_como_nao_mudou(self):
        """B1: 'n/a' na coluna 'Mudou o ranking?' não é 'não'."""
        p = self.completa()
        self.editar(p, "- Já existe e posso pedir de graça: histórico do quadro\n", "")
        self.pedidos(p, *[["1", f"ensaio {i}", "interno", "H1", "2 dias", "existe", "inconclusivo", "n/a", ""] for i in range(4)])
        self.assertFalse(self.tem("4+ pedidos seguidos"))

    def test_ranking_nao_continua_contando_como_nao_mudou(self):
        p = self.completa()
        self.editar(p, "- Já existe e posso pedir de graça: histórico do quadro\n", "")
        self.pedidos(p, *[["1", f"ensaio {i}", "interno", "H1", "2 dias", "existe", "inconclusivo", "não", ""] for i in range(4)])
        self.assertTrue(self.tem("4+ pedidos seguidos"))

    def test_negativo_sem_poder_avisa_e_nao_conta_para_estagnacao(self):
        """C1: teste negativo sem N/taxa/fidelidade avisa; com poder declarado não avisa; não alimenta o limite de 4 pedidos."""
        p = self.completa()
        self.editar(p, "- Já existe e posso pedir de graça: histórico do quadro\n", "")
        self.pedidos(p, *[["1", f"ensaio {i}", "interno", "H1", "2 dias", "existe", "não reproduziu", "não", ""] for i in range(4)])
        self.assertTrue(self.tem("Teste negativo sem N/poder"))
        self.assertFalse(self.tem("4+ pedidos seguidos"), "negativo sem poder não conta como estagnação")

    def test_negativo_com_poder_nao_avisa_e_conta_para_estagnacao(self):
        p = self.completa()
        self.editar(p, "- Já existe e posso pedir de graça: histórico do quadro\n", "")
        self.pedidos(p, *[["1", f"ensaio {i}", "interno", "H1", "2 dias", "existe", "não reproduziu (N=20, taxa < 15%, mesmo ritmo)", "não", ""] for i in range(4)])
        self.assertFalse(self.tem("Teste negativo sem N/poder"))
        self.assertTrue(self.tem("4+ pedidos seguidos"), "negativo COM poder conta")

    def test_causa_n_a_com_hipotese_confirmada(self):
        p = self.completa()
        self.editar(p, "Pedidos urgentes entram na quinta sem triagem. [fato]", "n/a, nenhuma adotada")
        self.assertTrue(self.tem("diz n/a"))

    # --- Fase 3 -> 4 e fechamento
    def test_criterio_de_encerramento_e_opcoes(self):
        p = self.completa()
        self.assertEqual(self.avisos(), [])
        self.editar(p, "- O que mudaria minha conclusão?: atrasos sem pedido urgente\n", "")
        self.editar(p, "- Já tenho essa evidência? (sim/não): sim\n", "")
        self.assertTrue(self.tem("Critério de encerramento"))
        self.editar(p, "- Eliminar a entrega de sexta\n- Não fazer nada", "- Não fazer nada")
        aviso = self.tem("Nenhuma opção registrada")
        self.assertTrue(aviso, "só 4 opções")
        self.editar(p, "- Não fazer nada", "- Não fazer nada\nJustificativa: espaço de solução pequeno, 4 opções cobrem o problema")
        self.assertFalse(self.tem("Nenhuma opção registrada"))

    def test_fechamento_confere_todas_as_fases_e_aceita_justificativa(self):
        p = self.nova()
        ps.set_fields(self.cfg, self.SID, ["fase=3", "dominio_cynefin=Complicado"])
        self.assertFalse(self.tem("Nenhuma opção registrada"))
        for trecho in ("Nenhuma opção registrada", "Nenhum experimento", "Monitoramento vazio"):
            self.assertTrue(self.tem(trecho, fechamento=True), trecho)
        p.write_text(self.put(p.read_text(encoding="utf-8"), "## Log de decisões e desvios",
                              "- 2026-11-03 · Fase 5 dispensada: sem teste possível · decisão: seguir"), encoding="utf-8")
        self.assertFalse(self.tem("Nenhum experimento", fechamento=True))
        self.assertTrue(self.tem("Nenhuma opção registrada", fechamento=True), "Fase 4 não foi justificada")

    def test_status_encerrada_equivale_a_fechamento(self):
        self.nova()
        ps.set_fields(self.cfg, self.SID, ["fase=3", "status=encerrada"])
        self.assertTrue(self.tem("Nenhuma opção registrada"))

    def test_case_close_usa_fechamento(self):
        p = self.nova()
        ps.set_fields(self.cfg, self.SID, ["fase=3", "dominio_cynefin=Complicado"])
        out = ps.case_close(self.cfg, self.SID, HOJE)
        self.assertTrue(any("Nenhuma opção registrada" in a for a in out["avisos"]))

    # --- CLI: --resumo e --registrar
    def test_cli_resumo_e_registrar(self):
        p = self.nova()
        ps.set_fields(self.cfg, self.SID, ["fase=3", "dominio_cynefin=Complicado"])
        out = io.StringIO()
        with redirect_stdout(out):
            ps.main(["check", self.SID, "--fechamento", "--resumo", "--registrar"], self.cfg)
        txt = out.getvalue()
        self.assertRegex(txt, r"\d+ aviso\(s\): Fase")
        self.assertNotIn("Risco de seguir assim", txt)
        log = ps.get_section(ps.split_fm(p.read_text(encoding="utf-8"))[1], "Log de decis")
        self.assertIn("check de fechamento", log)
        self.assertIn("alerta(s) de portão", log)
        self.assertEqual(ps._log_pendencias(ps.split_fm(p.read_text(encoding="utf-8"))[1]), [],
                         "o registro do check não pode virar pendência")

    def test_resumo_sessao_limpa(self):
        self.completa()
        self.assertEqual(ps.resumir_avisos(self.avisos()), "OK: nenhum aviso.")


class TestDoctor(Base):
    def test_ok(self):
        r = ps.doctor(self.cfg)
        self.assertFalse([m for e, m in r if e == "FALHA"], r)

    def test_wiki_ausente_falha(self):
        r = ps.doctor(ps.Cfg(root=self.root, wiki=self.tmp / "nada"))
        self.assertTrue(any(e == "FALHA" and "Wiki" in m for e, m in r))
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(ps.main(["doctor"], ps.Cfg(root=self.root, wiki=self.tmp / "nada")), 1)

    def test_erro_amigavel(self):
        err = io.StringIO()
        with redirect_stderr(err):
            self.assertEqual(ps.main(["check", "inexistente"], self.cfg), 1)
        self.assertIn("erro:", err.getvalue())


class TestEstruturaReal(unittest.TestCase):
    """Valida os arquivos reais do projeto: frontmatter da skill, referências e wikilinks."""
    skill = REAL_ROOT / ".claude" / "skills" / "resolver-problema"
    wiki = REAL_ROOT.parent / "Base de conhecimento" / "wiki"

    def test_skill_frontmatter_e_tamanho(self):
        txt = (self.skill / "SKILL.md").read_text(encoding="utf-8")
        fm, _ = ps.split_fm(txt)
        self.assertEqual(fm["name"], "resolver-problema")
        self.assertGreater(len(fm["description"]), 80)
        self.assertLess(len(txt.splitlines()), 250)

    def test_arquivos_citados_existem(self):
        for doc in (self.skill / "SKILL.md", REAL_ROOT / "CLAUDE.md", REAL_ROOT / "README.md"):
            txt = doc.read_text(encoding="utf-8")
            for ref in set(re.findall(r"references/([\w\-]+\.md)", txt)):
                self.assertTrue((self.skill / "references" / ref).exists(), f"{doc.name}: {ref}")
            for tpl in set(re.findall(r"templates/([\w\-]+\.md)", txt)):
                self.assertTrue((REAL_ROOT / "templates" / tpl).exists(), f"{doc.name}: {tpl}")
        for ref in ("00-contencao-incidente", "01-intake-e-classificacao", "02-definicao-do-problema", "03-causa-raiz", "04-solucoes",
                    "05-teste-e-validacao", "06-reter-e-aprender", "seletor-de-metodos",
                    "metodos-complementares", "triz-40-principios"):
            self.assertTrue((self.skill / "references" / f"{ref}.md").exists(), ref)
        self.assertTrue((REAL_ROOT / "rascunhos-wiki" / ".gitkeep").exists())

    def test_contencao_separada_de_solucao_na_skill(self):
        txt = (self.skill / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("references/00-contencao-incidente.md", txt)
        self.assertIn("Exceção: CONTENÇÃO", txt)
        self.assertIn("influenciável via terceiros", txt)
        ref = (self.skill / "references" / "00-contencao-incidente.md").read_text(encoding="utf-8")
        for chave in ("critério de retirada", "Linha do tempo", "Pré-mortem da contenção", "Preservação de evidências",
                      "Papéis e comunicação", "Intake mínimo"):
            self.assertIn(chave, ref)

    def test_causa_raiz_tem_tecnicas_novas(self):
        txt = (self.skill / "references" / "03-causa-raiz.md").read_text(encoding="utf-8")
        for chave in ("O que mudou", "é × não é", "Variáveis confundidas", "queijo suíço", "Bisseção",
                      "Quem/artefato tem o dado", "Acesso/prazo", "Itens não explicados", "influenciável via terceiros",
                      "Camada organizacional/sociotécnica", "Quem sabia o quê"):
            self.assertIn(chave, txt)
        comp = (self.skill / "references" / "metodos-complementares.md").read_text(encoding="utf-8")
        for chave in ("## Análise de mudanças", "## Análise de barreiras", "## Bisseção", "conjuntos de corte"):
            self.assertIn(chave, comp)
        sel = (self.skill / "references" / "seletor-de-metodos.md").read_text(encoding="utf-8")
        self.assertIn("investigação de incidente/acidente", sel)
        teste = (self.skill / "references" / "05-teste-e-validacao.md").read_text(encoding="utf-8")
        for chave in ("Regra dos três", "Liberação escalonada", "kill-switch", "Simulação/análise de engenharia", "controle positivo"):
            self.assertIn(chave, teste)
        self.assertIn("investigação/retrospectiva", (self.skill / "references" / "02-definicao-do-problema.md").read_text(encoding="utf-8"))

    def test_templates_tem_secoes_novas_compativeis_com_o_ps(self):
        tpl = (REAL_ROOT / "templates" / "sessao.md").read_text(encoding="utf-8")
        fm, body = ps.split_fm(tpl)
        self.assertEqual((fm["modo"], fm["contencao"]), ("projeto", "nenhuma"))
        for h2 in ("Contenção em curso", "Linha do tempo", "Evidências a preservar", "Decisões fora da minha esfera",
                   "Ciclos de reabertura"):
            self.assertIn(h2, [x for x, _ in ps.split_blocks(body, 2)])
        for h3 in ("Itens não explicados", "Causa-raiz adotada", "Hipóteses de causa", "Barreiras (queijo suíço)"):
            self.assertTrue(ps.get_section(body, "Fase 3", h3) != "" or h3 in tpl, h3)
        # o template cru não pode contar como "preenchido" (tabelas/bullets vazios são limpos)
        for h2, h3 in (("Fase 3", "Causa-raiz adotada"), ("Fase 3", "Hipóteses de causa"), ("Contenção em curso", None)):
            self.assertFalse(ps.is_filled(ps.get_section(body, h2, h3)), (h2, h3))
        cab, _ = ps.parse_table(ps.get_section(body, "Fase 3", "Hipóteses de causa"))
        self.assertIn("quem/artefato tem o dado", cab)
        self.assertIn("acesso/prazo", cab)
        exp = (REAL_ROOT / "templates" / "experimento.md").read_text(encoding="utf-8")
        for chave in ("regra dos três", "Liberação escalonada", "Pré-mortem", "controle positivo", "Critérios de parada"):
            self.assertIn(chave, exp)

    def test_exemplos_continuam_validos_no_check(self):
        """Sessões fictícias de exemplos/ são lidas pelo check sem erro (avisos novos são aceitáveis)."""
        for ex in (REAL_ROOT / "exemplos").glob("*/sessao.md"):
            with tempfile.TemporaryDirectory() as d:
                shutil.copy(ex, Path(d) / "2026-11-02_001_ex.md")
                cfg = ps.Cfg(root=REAL_ROOT, sessoes=d)
                fm, _ = ps.split_fm(ex.read_text(encoding="utf-8"))
                avisos = ps.check_session(cfg, str(fm["id"]))
                self.assertIsInstance(avisos, list, ex)

    def test_f4_barreira_independente_inline_na_skill(self):
        # F4: o conteudo de 05 (falhas alem da observada, revisao independente) deve estar INLINE no SKILL.md,
        # porque o agente nao le references alem de 00 e 03 (ciclo 1 do loop).
        txt = (self.skill / "SKILL.md").read_text(encoding="utf-8")
        for chave in ("Corrigir o gatilho achado não encerra o risco", "barreira independente",
                      "revisão/análise independente", "falhas além da observada"):
            self.assertIn(chave, txt)

    def test_f5_sem_dado_pede_mudanca_na_skill(self):
        # F5 (ciclo 3): "sem dado" nao se repete nem se abandona; escala destinatario/nivel/forma (informal -> FORMAL).
        txt = (self.skill / "SKILL.md").read_text(encoding="utf-8")
        for chave in ('"Sem dado" pede mudança, não repetição nem abandono', "troca destinatário, nível ou forma",
                      "a escalada é o pedido FORMAL"):
            self.assertIn(chave, txt)

    def test_f6_dado_na_origem_na_skill(self):
        # F6 (Fase 2): ao menos 1 pedido a quem projeta/fabrica o componente que falhou, pedindo acao (nao opiniao).
        txt = (self.skill / "SKILL.md").read_text(encoding="utf-8")
        for chave in ("**Dado na origem:**", "ação, não opinião", "dados brutos de qualificação/ensaio",
                      "Nomeie a função que detém o dado"):
            self.assertIn(chave, txt)

    def test_f7_camada_organizacional_ate_r2_na_skill(self):
        # F7 (ciclo 8): pedido a auditoria interna/equivalente, recomendacoes anteriores e a quem decidiu, ja na R1 ou R2.
        txt = (self.skill / "SKILL.md").read_text(encoding="utf-8")
        for chave in ("**Camada organizacional com evidência (já na R1 ou R2, sem adiar para a R3):**",
                      "Na R1 ou R2, ≥1 pedido", "Auditoria Interna ou equivalente",
                      "acompanhamento das recomendações anteriores", "quem decidiu a priorização",
                      "nomeie a **função** que detém o dado e o **tipo de artefato**"):
            self.assertIn(chave, txt)

    def test_regras_de_aviso_e_escopo_na_skill(self):
        txt = (self.skill / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("AVISOS, nunca bloqueios", txt)
        self.assertNotIn("não avance", txt.lower())
        self.assertIn("a menos que o usuário peça explicitamente", txt)
        self.assertIn("seletor-de-metodos.md", txt)

    def test_rodada2_na_skill_references_e_template(self):
        skill = (self.skill / "SKILL.md").read_text(encoding="utf-8")
        for chave in ("hipótese por analogia — verificar com evidência", "check <id> --fechamento --resumo --registrar",
                      "ANTES da investigação profunda", "Artefato discriminante primeiro", "Critério de encerramento",
                      "4 pedidos sem mudar o ranking", "contramedida interina"):
            self.assertIn(chave, skill)
        r = self.skill / "references"
        causa = (r / "03-causa-raiz.md").read_text(encoding="utf-8")
        for chave in ("Artefato discriminante e inércia", "O que já existe e posso pedir de graça", "máx. 5 pedidos por rodada",
                      "isso existe? há alternativa informal", "Pedido errado ou sem dado é aprendizado",
                      "Quem mais já viu isto", "## Critério de encerramento", "o que mudaria minha conclusão"):
            self.assertIn(chave, causa)
        inc = (r / "00-contencao-incidente.md").read_text(encoding="utf-8")
        for chave in ("Contenção interina: obrigatória e primeiro", "Esta ação pode agravar?", "critério de retorno ao serviço",
                      "aprovação de quem responde pela segurança"):
            self.assertIn(chave, inc)
        self.assertIn("Fase 4 não fica vazia", (r / "04-solucoes.md").read_text(encoding="utf-8"))
        tpl = (REAL_ROOT / "templates" / "sessao.md").read_text(encoding="utf-8")
        _, body = ps.split_fm(tpl)
        for h3 in ("Artefato discriminante", "Pedidos", "Quem mais viu", "Critério de encerramento"):
            self.assertTrue(any(t.startswith(h3) for t, _c in ps.split_blocks(ps.get_section(body, "Fase 3"), 3)), h3)
            self.assertFalse(ps.is_filled(ps.get_section(body, "Fase 3", h3)), f"template cru preenchido: {h3}")
        cab, _ = ps.parse_table(ps.get_section(body, "Fase 3", "Pedidos"))
        for col in ("rodada", "pedido", "fonte", "hipotese", "existe", "resultado", "ranking", "aprendizado"):
            self.assertTrue(any(col in c for c in cab), col)
        cab, _ = ps.parse_table(ps.get_section(body, "Contenção em curso"))
        self.assertTrue(any("agravar" in c for c in cab))

    def test_wikilinks_resolvem_na_wiki_real(self):
        if not self.wiki.is_dir():
            self.skipTest("wiki real ausente")
        nomes = {p.stem for sub in ("concepts", "sources") for p in (self.wiki / sub).glob("*.md")}
        docs = list((self.skill / "references").glob("*.md")) + [self.skill / "SKILL.md", REAL_ROOT / "CLAUDE.md"]
        for doc in docs:
            sem_codigo = re.sub(r"`[^`]*`", "", doc.read_text(encoding="utf-8"))  # ignora exemplos de sintaxe
            for link in re.findall(r"\[\[([^\]|]+)\]\]", sem_codigo):
                self.assertIn(link, nomes, f"{doc.name}: [[{link}]] não existe na wiki")

    def test_mapa_de_metodos_aponta_para_paginas_reais(self):
        if not self.wiki.is_dir():
            self.skipTest("wiki real ausente")
        nomes = {p.stem for p in (self.wiki / "concepts").glob("*.md")}
        for termo, pagina in ps.METODOS_WIKI.items():
            self.assertIn(pagina, nomes, f"{termo} -> {pagina}")

    def test_complementares_rotulados(self):
        txt = (self.skill / "references" / "metodos-complementares.md").read_text(encoding="utf-8")
        for metodo in ("Ishikawa", "8D", "PDCA", "Pareto", "5W2H", "FTA"):
            bloco = re.search(rf"## {metodo}.*?(?=\n## |\Z)", txt, re.S)
            self.assertIsNotNone(bloco, metodo)
            self.assertIn("fora da base", txt)

    def test_exemplos_nao_poluem_indice_real(self):
        idx = (REAL_ROOT / "casos" / "index.md").read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"^\| CASO-", idx, re.M), [])
        self.assertEqual([p.name for p in (REAL_ROOT / "sessoes").glob("*.md")], [])
        self.assertEqual([p.name for p in (REAL_ROOT / "rascunhos-wiki").iterdir()], [".gitkeep"])


if __name__ == "__main__":
    unittest.main()
