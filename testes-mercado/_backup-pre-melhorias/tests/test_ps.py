"""Testes da CLI tools/ps.py (unittest, stdlib). Rodar: python -m unittest discover -s tests"""
import datetime as dt
import hashlib
import io
import re
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout, redirect_stderr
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
        t = self.put(t, "### Hipóteses de causa", "| H1 | confirma | refuta | olhar o quadro | aberta |")
        t = self.put(t, "### Causa-raiz adotada", "Pedidos urgentes entram na quinta sem triagem.")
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
        for ruim in (["fase=9"], ["status=x"], ["titulo=x"], ["fase"]):
            with self.assertRaises(ps.PsError):
                ps.set_fields(self.cfg, "2026-11-02-001", ruim)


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
        for ref in ("01-intake-e-classificacao", "02-definicao-do-problema", "03-causa-raiz", "04-solucoes",
                    "05-teste-e-validacao", "06-reter-e-aprender", "seletor-de-metodos",
                    "metodos-complementares", "triz-40-principios"):
            self.assertTrue((self.skill / "references" / f"{ref}.md").exists(), ref)
        self.assertTrue((REAL_ROOT / "rascunhos-wiki" / ".gitkeep").exists())

    def test_regras_de_aviso_e_escopo_na_skill(self):
        txt = (self.skill / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("AVISOS, nunca bloqueios", txt)
        self.assertNotIn("não avance", txt.lower())
        self.assertIn("a menos que o usuário peça explicitamente", txt)
        self.assertIn("seletor-de-metodos.md", txt)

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
