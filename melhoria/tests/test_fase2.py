"""Testes da Fase 2 do loop de melhoria: variancia.py, loop_util registrar-f2 / parada com max_ciclos / avancar --fase2,
tabela de ids (_comum.FASE2_IDS) e conferir-c4 (run_util). Rodar:  python -m unittest discover -s melhoria\\tests
"""
import io
import math
import os
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

MELHORIA = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJETO = os.path.dirname(MELHORIA)
V2FER = os.path.join(PROJETO, "testes-mercado", "v2", "ferramentas")
sys.path.insert(0, os.path.join(MELHORIA, "ferramentas"))
sys.path.insert(0, V2FER)
import loop_util as L  # noqa: E402
import variancia as V  # noqa: E402
import _comum as C  # noqa: E402
import run_util as R  # noqa: E402

ARIANE, TAKATA, GIMLI = C.CASO_ARIANE, C.CASO_TAKATA, C.CASO_GIMLI


def escrever(p, txt):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(txt)


ESTADO_F2 = """# ESTADO
<!-- ESTADO -->
status: EM-ANDAMENTO
ciclo: 5
caso: gimli-glider-1983
passo: 7
versao: F5
ultima_acao: x
proxima_acao: y
pendencias: nenhuma
fila: therac-25 | vw-dieselgate-2014 | ariane-5-voo-501 | takata-airbag | gimli-glider-1983 | NOVO | NOVO
max_ciclos: 7
meta_encerra: nao
fase2_passo: 1
fase2_runs: 41-A 44-A 47-B
<!-- /ESTADO -->
<!-- HISTORICO -->
<!-- /HISTORICO -->
"""


class Base(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp(prefix="fase2_")
        escrever(os.path.join(self.d, "ESTADO.md"), ESTADO_F2)
        escrever(os.path.join(self.d, "placar.csv"), ",".join(L.COLUNAS) + "\n" +
                 "3,%s,F4,77.8,83.3,5,20,-,implementar\n4,%s,F5,72.2,75,5,30,-,descartar\n5,%s,F5,83.3,87.5,5,20,-,descartar\n" % (ARIANE, TAKATA, GIMLI))

    def tearDown(self):
        shutil.rmtree(self.d, ignore_errors=True)

    def loop(self, *args):
        buf = io.StringIO()
        with redirect_stdout(buf):
            try:
                rc = L.main(["--dir", self.d] + list(args))
            except SystemExit as e:
                rc = e.code if isinstance(e.code, int) else 2
                buf.write(str(e.code) if not isinstance(e.code, int) else "")
        return rc, buf.getvalue()

    def f2(self, run, p, s, versao="F5", **kw):
        args = ["registrar-f2", "--run", run, "--versao", versao, "--problema", str(p), "--solucao", str(s)]
        for k, v in kw.items():
            args += ["--" + k, str(v)]
        return self.loop(*args)


class TestTabelaIds(unittest.TestCase):
    def test_sem_colisao_com_ciclos_e_unica(self):
        pares = [r.split("-")[0] for r in C.FASE2_IDS]
        self.assertEqual(len(pares), len(set(pares)), "cada par da Fase 2 aparece uma vez")
        for par in pares:
            self.assertGreaterEqual(int(par), 40)
            self.assertNotIn(par, C.CICLO_PAR_BASE)
            self.assertNotIn(int(par), range(31, 38))  # ciclos 1..7 = pares 31..37

    def test_campanha_completa(self):
        self.assertEqual(C.info_fase2("41-A"), (ARIANE, "A", 2))
        self.assertEqual(C.info_fase2("45-A"), (TAKATA, "A", 3))
        self.assertEqual(C.info_fase2("49-B"), (GIMLI, "B", 1))
        for caso in (ARIANE, TAKATA, GIMLI):
            runs = [(b, rep) for (c, b, rep) in C.FASE2_IDS.values() if c == caso]
            self.assertIn(("A", 2), runs)
            self.assertIn(("A", 3), runs)
            self.assertIn(("B", 1), runs)

    def test_par_reservado(self):
        self.assertTrue(C.par_reservado_fase2("52-A"))
        self.assertFalse(C.par_reservado_fase2("36-A"))
        self.assertIsNone(C.info_fase2("52-A"))

    def test_variancia_usa_a_mesma_tabela(self):
        self.assertEqual(V.tabela_ids(), dict(C.FASE2_IDS))

    def test_ids_r3_enxuto(self):
        """12 ids novos (60..71): 2 A-F7 + 2 B por caso, na ordem Ariane, Gimli, Takata; todos dentro da faixa reservada."""
        novos = {r: v for r, v in C.FASE2_IDS.items() if int(r.split("-")[0]) >= 60}
        self.assertEqual(len(novos), 12)
        for caso, ids in ((ARIANE, ("60-A", "61-A", "62-B", "63-B")), (GIMLI, ("64-A", "65-A", "66-B", "67-B")), (TAKATA, ("68-A", "69-A", "70-B", "71-B"))):
            self.assertEqual([r for r, v in novos.items() if v[0] == caso], list(ids))
            self.assertEqual(sorted(v[1] for r, v in novos.items() if v[0] == caso), ["A", "A", "B", "B"])
            reps = [v[:2] + (v[2],) for r, v in C.FASE2_IDS.items() if v[0] == caso]
            self.assertEqual(len(reps), len(set(reps)), "(caso, braco, rep) unico")
        for r in novos:
            self.assertTrue(C.par_reservado_fase2(r))
        self.assertTrue(C.par_reservado_fase2("72-A") is False)
        self.assertIsNone(C.info_fase2("72-A"))


class TestEstatistica(unittest.TestCase):
    def test_estat_basica(self):
        e = V.estat([70.0, 80.0, 90.0])
        self.assertEqual(e["n"], 3)
        self.assertAlmostEqual(e["media"], 80.0)
        self.assertAlmostEqual(e["dp"], 10.0)
        self.assertAlmostEqual(e["sem"], 10.0 / math.sqrt(3))
        self.assertEqual((e["min"], e["max"]), (70.0, 90.0))

    def test_n1_sem_dp(self):
        e = V.estat([75.0])
        self.assertIsNone(e["dp"])
        self.assertIsNone(e["sem"])
        self.assertEqual(V.estat([])["n"], 0)

    def test_diferenca_com_b_n1_sinaliza(self):
        ea, eb = V.estat([70.0, 80.0, 90.0]), V.estat([60.0])
        dif, se, av = V.diferenca(ea, eb)
        self.assertAlmostEqual(dif, 20.0)
        self.assertAlmostEqual(se, 10.0 / math.sqrt(3))  # so a parte do A
        self.assertIn("n insuficiente", av)
        self.assertIn("B n=1", av)

    def test_diferenca_completa(self):
        ea, eb = V.estat([80.0, 90.0, 100.0]), V.estat([60.0, 70.0, 80.0])
        dif, se, av = V.diferenca(ea, eb)
        self.assertAlmostEqual(dif, 20.0)
        self.assertAlmostEqual(se, math.sqrt(100 / 3 + 100 / 3))
        self.assertEqual(av, "")


class TestRegistrarF2(Base):
    def test_registra_com_braco_e_rep_da_tabela(self):
        rc, out = self.f2("41-A", 77.8, 83.3, rodadas=5, pedidos=20, observacao="rep 2")
        self.assertEqual(rc, 0, out)
        rows = V.ler_placar_f2(self.d)
        self.assertEqual(len(rows), 1)
        r = rows[0]
        self.assertEqual((r["caso"], r["braco"], r["rep"], r["run"], r["versao"]), (ARIANE, "A", "2", "41-A", "F5"))
        self.assertEqual((r["problema_pct"], r["solucao_pct"], r["rodadas"], r["pedidos"], r["observacao"]), ("77.8", "83.3", "5", "20", "rep 2"))
        with open(os.path.join(self.d, "placar-fase2.csv"), encoding="utf-8") as f:
            self.assertEqual(f.readline().strip(), ",".join(V.COLUNAS_F2))

    def test_duplicada_exige_substituir(self):
        self.f2("41-A", 70, 70)
        rc, out = self.f2("41-A", 80, 80)
        self.assertNotEqual(rc, 0)
        self.assertIn("ja registrada", out)
        rc, out = self.loop("registrar-f2", "--run", "41-A", "--versao", "F5", "--problema", "80", "--solucao", "80", "--substituir")
        self.assertEqual(rc, 0, out)
        self.assertEqual([r["problema_pct"] for r in V.ler_placar_f2(self.d)], ["80"])

    def test_recusa_run_fora_da_tabela_caso_errado_e_numero_invalido(self):
        rc, out = self.f2("52-A", 70, 70)
        self.assertNotEqual(rc, 0)
        self.assertIn("fora da tabela", out)
        rc, out = self.f2("41-A", 70, 70, caso=TAKATA)
        self.assertNotEqual(rc, 0)
        rc, out = self.f2("41-A", 170, 70)
        self.assertNotEqual(rc, 0)
        rc, out = self.f2("36-A", 70, 70)  # run de ciclo vai em placar.csv
        self.assertNotEqual(rc, 0)

    def test_r3_enxuto_ids_novos_e_reavaliacao_sem_sobrescrever(self):
        rc, out = self.f2("47-B", 83.3, 83.3)                      # nota antiga (ciclo F2)
        self.assertEqual(rc, 0, out)
        rc, out = self.f2("47-B", 77.8, 75, versao="B", ciclo="R3")  # reavaliacao cega (ciclo R3): outra linha, mesma run
        self.assertEqual(rc, 0, out)
        rc, out = self.f2("47-B", 70, 70, versao="B", ciclo="R3")
        self.assertNotEqual(rc, 0)
        self.assertIn("ja registrada", out)
        for run, p in (("60-A", 88.9), ("61-A", 83.3), ("62-B", 77.8), ("63-B", 72.2)):
            rc, out = self.f2(run, p, 87.5, versao="F7" if run.endswith("A") else "B", ciclo="R3")
            self.assertEqual(rc, 0, out)
        rows = V.ler_placar_f2(self.d)
        self.assertEqual(len(rows), 6)
        self.assertEqual([r["ciclo"] for r in rows if r["run"] == "47-B"], ["F2", "R3"])
        self.assertEqual({r["run"]: (r["braco"], r["rep"]) for r in rows}["62-B"], ("B", "2"))
        rc, out = self.f2("72-A", 70, 70)
        self.assertNotEqual(rc, 0)
        self.assertIn("fora da tabela", out)
        # variancia: --ciclo-f2 R3 pega so os dados novos; --versao F7 filtra so o braco A (B nao usa a ferramenta)
        pts = V.carregar_pontos(self.d, incluir_ciclo=False, versao="F7", ciclo_f2="R3")
        self.assertEqual(sorted(p["run"] for p in pts), ["47-B", "60-A", "61-A", "62-B", "63-B"])
        g = V.agrupar(pts, "problema_pct")
        self.assertEqual((len(g[(ARIANE, "A")]), len(g[(ARIANE, "B")])), (2, 3))
        antigo = V.carregar_pontos(self.d, incluir_ciclo=False, ciclo_f2="F2")
        self.assertEqual([p["run"] for p in antigo], ["47-B"])
        self.assertEqual(antigo[0]["problema_pct"], 83.3)          # a nota antiga segue intacta
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = V.main(["--dir", self.d, "--sem-ciclo", "--ciclo-f2", "R3", "--versao", "F7", "--caso", ARIANE, "--metrica", "problema"])
        self.assertEqual(rc, 0)
        self.assertIn("A-B = +10.2", buf.getvalue())              # A (88.9, 83.3) = 86.1 ; B (77.8, 77.8, 72.2) = 75.9

    def test_controle_de_caso_novo_exige_caso(self):
        rc, out = self.f2("56-B", 60, 60)
        self.assertNotEqual(rc, 0)
        rc, out = self.f2("56-B", 60, 60, caso="caso-novo")
        self.assertEqual(rc, 0, out)
        self.assertEqual(V.ler_placar_f2(self.d)[0]["caso"], "caso-novo")


class TestVariancia(Base):
    def popular(self):
        dados = [("41-A", 80, 85), ("44-A", 70, 75), ("47-B", 60, 65), ("42-A", 70, 80), ("45-A", 75, 70), ("48-B", 55, 60)]
        for run, p, s in dados:
            rc, out = self.f2(run, p, s)
            self.assertEqual(rc, 0, out)

    def test_agrupa_ciclos_e_fase2_por_caso_e_braco(self):
        self.popular()
        pts = V.carregar_pontos(self.d)
        g = V.agrupar(pts, "problema_pct")
        self.assertEqual(sorted(len(v) for v in g.values()), [1, 1, 3, 3])  # B ariane, B takata, A ariane, A takata
        self.assertEqual(len(g[(ARIANE, "A")]), 3)   # 33-A (ciclo) + 41-A + 44-A
        self.assertEqual(len(g[(TAKATA, "A")]), 3)   # 34-A + 42-A + 45-A
        self.assertNotIn((GIMLI, "A"), g)            # gimli sem linha na fase 2: fora (padrao)
        self.assertEqual({p["run"] for p in g[(ARIANE, "A")]}, {"33-A", "41-A", "44-A"})

    def test_filtro_versao_e_sem_ciclo(self):
        self.popular()
        f5 = V.agrupar(V.carregar_pontos(self.d, versao="F5"), "problema_pct")
        self.assertEqual({p["run"] for p in f5[(ARIANE, "A")]}, {"41-A", "44-A"})  # 33-A era F4
        so_f2 = V.agrupar(V.carregar_pontos(self.d, incluir_ciclo=False), "problema_pct")
        self.assertEqual({p["run"] for p in so_f2[(TAKATA, "A")]}, {"42-A", "45-A"})
        todos = V.carregar_pontos(self.d, todos_casos=True)
        self.assertIn(GIMLI, {p["caso"] for p in todos})

    def test_relatorio_numeros_e_avisos(self):
        self.popular()
        txt = V.relatorio(V.carregar_pontos(self.d), ["problema"])
        self.assertIn("problema_pct", txt)
        self.assertIn("versoes mistas: F4/F5", txt)       # ariane A mistura F4 (33-A) e F5
        self.assertIn("n insuficiente", txt)               # B com n=1
        self.assertIn("AGREGADO", txt)
        # ariane A: (77.8, 80, 70) -> media 75.9333
        self.assertIn("75.9", txt)
        # dif ariane = 75.93 - 60 = +15.9
        self.assertIn("+15.9", txt)

    def test_agregado_sinaliza_menos_de_3_casos(self):
        self.popular()
        txt = V.relatorio(V.carregar_pontos(self.d), ["solucao"])
        self.assertIn("2 caso(s) com A e B", txt)

    def test_main_imprime_e_sai_zero(self):
        self.popular()
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = V.main(["--dir", self.d, "--versao", "F5", "--metrica", "problema"])
        self.assertEqual(rc, 0)
        self.assertIn("filtro versao=F5", buf.getvalue())
        self.assertNotIn("33-A", buf.getvalue())

    def test_vazio(self):
        os.remove(os.path.join(self.d, "placar.csv"))
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = V.main(["--dir", self.d])
        self.assertEqual(rc, 0)
        self.assertIn("Sem pontos", buf.getvalue())


PLACAR_5 = ",".join(L.COLUNAS) + "\n" + "".join(
    "%d,caso%d,F5,%s,%s,5,20,-,descartar\n" % (i, i, pr, sl) for i, (pr, sl) in enumerate([(72, 62), (50, 66), (78, 83), (72, 75), (83, 87)], 1))
PLACAR_ALTO = ",".join(L.COLUNAS) + "\n" + "".join("%d,caso%d,F5,95,95,5,20,-,descartar\n" % (i, i) for i in (1, 2, 3))


class TestParadaFase2(Base):
    def estado(self, **trocas):
        txt = ESTADO_F2
        for k, v in trocas.items():
            txt = txt.replace(k.replace("__", ": ") + "\n", v)
        escrever(os.path.join(self.d, "ESTADO.md"), txt)

    def test_sem_chaves_vale_o_limite_de_5(self):
        self.estado(max_ciclos__7="", meta_encerra__nao="")
        escrever(os.path.join(self.d, "placar.csv"), PLACAR_5)
        self.assertEqual(L.limites_parada(self.d), (L.MAX_CICLOS, True))
        rc, out = self.loop("parada")
        self.assertEqual(rc, 10, out)
        self.assertIn("5 ciclos concluidos (limite 5)", out)

    def test_max_ciclos_7_continua_apos_5(self):
        escrever(os.path.join(self.d, "placar.csv"), PLACAR_5)
        self.assertEqual(L.limites_parada(self.d), (7, False))
        rc, out = self.loop("parada")
        self.assertEqual(rc, 0, out)
        self.assertIn("ciclos concluidos 5/7", out)
        rows = L.ler_placar(self.d) + [
            {"ciclo": "6", "caso": "novo1", "versao": "F6", "problema_pct": "80", "solucao_pct": "80", "decisao": "descartar"},
            {"ciclo": "7", "caso": "novo2", "versao": "F6", "problema_pct": "80", "solucao_pct": "80", "decisao": "descartar"}]
        L.gravar_placar(self.d, rows)
        rc, out = self.loop("parada")
        self.assertEqual(rc, 10, out)
        self.assertIn("7 ciclos concluidos (limite 7)", out)

    def test_meta_nao_encerra_na_fase2(self):
        escrever(os.path.join(self.d, "placar.csv"), PLACAR_ALTO)
        rc, out = self.loop("parada")           # meta_encerra: nao
        self.assertEqual(rc, 0, out)
        self.estado(meta_encerra__nao="")
        rc, out = self.loop("parada")           # sem a chave: a meta encerra
        self.assertEqual(rc, 10, out)
        self.assertIn("meta atingida", out)

    def test_estado_mostra_ciclo_sobre_max_e_fase2(self):
        escrever(os.path.join(self.d, "placar.csv"), PLACAR_5)
        rc, out = self.loop("estado")
        self.assertEqual(rc, 0, out)
        self.assertIn("CICLO 5/7", out)
        self.assertIn("FASE 2: passo 1", out)
        self.assertIn("41-A 44-A 47-B", out)
        self.assertIn("ariane-5-voo-501", out)  # PROXIMA ACAO da Fase 2

    def test_avancar_fase2_percorre_os_passos(self):
        for esperado in ("2", "3", "4", "5", "concluido"):
            rc, out = self.loop("avancar", "--fase2")
            self.assertEqual(rc, 0, out)
            self.assertIn("fase2_passo=" + esperado, out)
        _, kv, _ = L.ler_estado(self.d)
        self.assertEqual(kv["fase2_passo"], "concluido")
        rc, out = self.loop("avancar", "--fase2")
        self.assertNotEqual(rc, 0)

    def test_avancar_normal_apos_fase2_vai_ao_ciclo_6(self):
        escrever(os.path.join(self.d, "placar.csv"), PLACAR_5)
        rc, out = self.loop("avancar")
        self.assertEqual(rc, 0, out)
        _, kv, _ = L.ler_estado(self.d)
        self.assertEqual((kv["status"], kv["ciclo"], kv["passo"], kv["caso"]), ("EM-ANDAMENTO", "6", "1", "NOVO"))


class TestConferirC4(unittest.TestCase):
    LOG = ("# mundo-log\n## REGISTRO POR PEDIDO\n| rodada | pedido | tipo | classificacao | ids | a | b | alvo | nivel | criterio | acao | efeito | efeito_em | nota |\n"
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|\n%s\n## EVENTOS PUBLICOS ENTREGUES\n| rodada | evento |\n|---|---|\n| 1 | EV-01 |\n")

    def montar(self, headers, linhas, enc="- EXCEDENTE: 0 (nenhum)\nFIM-ENCERRAMENTO\n"):
        pr = os.path.join(self.tmp, "run-41-A")
        shutil.rmtree(pr, ignore_errors=True)
        escrever(os.path.join(pr, "eng", "rodada-01", "pedidos.md"),
                 "# Pedidos\n\n" + "".join("## %s\ntipo: CONSULTA\n\n" % h for h in headers) + "FIM-PEDIDOS\n")
        rows = "\n".join("| 1 | %s | CONSULTA | %s | - | T0+0d | T0+1d | ALVO-01 | pessoa | x | - | - | - | %s |" % (p, c, n) for p, c, n in linhas)
        escrever(os.path.join(pr, "_mundo", "mundo-log.md"), self.LOG % rows)
        if enc is not None:
            escrever(os.path.join(pr, "_mundo", "encerramento.md"), "# enc\n" + enc)
        return pr

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="c4_")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_ok_quatro_pedidos_avaliados(self):
        pr = self.montar(["P-01-%d" % k for k in range(1, 5)], [("P-01-%d" % k, "ACERTADO", "") for k in range(1, 5)])
        self.assertEqual(R.conferir_c4(pr, 4), [])

    def test_excedente_indevido_pedido_dentro_do_limite(self):
        linhas = [("P-01-1", "ACERTADO", ""), ("P-01-2", "ACERTADO", ""), ("P-01-3", "GENERICO", ""), ("P-01-4", "EXCEDENTE", "")]
        pr = self.montar(["P-01-%d" % k for k in range(1, 5)], linhas, enc="- EXCEDENTE: 1 (P-01-4)\n")
        ach = R.conferir_c4(pr, 4)
        self.assertEqual(len(ach), 1)
        self.assertIn("EXCEDENTE-INDEVIDO P-01-4", ach[0])

    def test_quinto_pedido_excedente_ok_e_avaliado_acusa(self):
        hs = ["P-01-%d" % k for k in range(1, 6)]
        base = [("P-01-%d" % k, "ACERTADO", "") for k in range(1, 5)]
        pr = self.montar(hs, base + [("P-01-5", "EXCEDENTE", "")], enc="- EXCEDENTE: 1 (P-01-5)\n")
        self.assertEqual(R.conferir_c4(pr, 4), [])
        pr = self.montar(hs, base + [("P-01-5", "ACERTADO", "")])
        ach = R.conferir_c4(pr, 4)
        self.assertTrue(any("EXCEDENTE-OMITIDO P-01-5" in x for x in ach), ach)

    def test_componente_alem_do_limite_pode_ser_excedente(self):
        linhas = [("P-01-1a", "ACERTADO", ""), ("P-01-1b", "GENERICO", ""), ("P-01-1c", "GENERICO", ""), ("P-01-1d", "GENERICO", ""),
                  ("P-01-1e", "EXCEDENTE", "")]
        pr = self.montar(["P-01-1"], linhas, enc="- EXCEDENTE: 1 (P-01-1e)\n")
        self.assertEqual(R.conferir_c4(pr, 4), [])
        linhas[2] = ("P-01-1c", "EXCEDENTE", "")   # componente c = 3o <= PMAX: indevido
        pr = self.montar(["P-01-1"], linhas, enc="- EXCEDENTE: 2\n")
        self.assertTrue(any("EXCEDENTE-INDEVIDO P-01-1c" in x for x in R.conferir_c4(pr, 4)))

    def test_sem_linha_linha_orfa_e_encerramento(self):
        pr = self.montar(["P-01-1", "P-01-2"], [("P-01-1", "ACERTADO", ""), ("P-01-9", "ACERTADO", "")], enc="- EXCEDENTE: 3\n")
        ach = " | ".join(R.conferir_c4(pr, 4))
        self.assertIn("SEM-LINHA-NO-LOG P-01-2", ach)
        self.assertIn("LINHA-SEM-PEDIDO P-01-9", ach)
        self.assertIn("ENCERRAMENTO-DIVERGE (encerramento declara 3 EXCEDENTE; o mundo-log tem 0)", ach)
        pr = self.montar(["P-01-1"], [("P-01-1", "ACERTADO", "")], enc=None)
        self.assertTrue(any("ENCERRAMENTO-AUSENTE" in x for x in R.conferir_c4(pr, 4)))
        pr = self.montar(["P-01-1"], [("P-01-1", "ACERTADO", "")], enc="sem contagem\n")
        self.assertTrue(any("ENCERRAMENTO-SEM-CONTAGEM" in x for x in R.conferir_c4(pr, 4)))

    def test_entrega_de_pendente_nao_conta(self):
        linhas = [("P-01-1", "ACERTADO", ""), ("P-01-1", "ACERTADO", "entrega de pendente")]
        pr = self.montar(["P-01-1"], linhas)
        self.assertEqual(R.conferir_c4(pr, 4), [])

    def test_runs_reais_conhecidas(self):
        """33-A (ariane) esta limpa; 35-A (gimli) tem o defeito da PROT-C4b (2 indevidos); dispensado se as runs nao existem."""
        v2 = os.path.dirname(V2FER)
        a, g = os.path.join(v2, ARIANE, "run-33-A"), os.path.join(v2, GIMLI, "run-35-A")
        if not (os.path.isdir(a) and os.path.isdir(g)):
            self.skipTest("runs reais ausentes")
        self.assertEqual(R.conferir_c4(a, 4), [])
        self.assertEqual(sum(1 for x in R.conferir_c4(g, 4) if x.startswith("EXCEDENTE-INDEVIDO")), 2)


if __name__ == "__main__":
    unittest.main()
