"""Testes do utilitario do loop de melhoria (melhoria\\ferramentas\\loop_util.py): registro, regra de parada, avancar, estado."""
import io
import os
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "melhoria", "ferramentas"))
import loop_util as L  # noqa: E402


FIXTURE = """# ESTADO (fixture de teste)
<!-- ESTADO -->
status: EM-ANDAMENTO
ciclo: 1
caso: therac-25
passo: 1
versao: F3
ultima_acao: inicio
proxima_acao: x
pendencias: nenhuma
fila: therac-25 | vw-dieselgate-2014 | NOVO | NOVO | NOVO
<!-- /ESTADO -->

## Historico
<!-- HISTORICO -->

| Ciclo | Caso |
|---|---|
| (nenhum ciclo concluido) | |
<!-- /HISTORICO -->
resto do arquivo
"""


def ler_txt(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


class Base(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp(prefix="loop_")
        with open(os.path.join(self.d, "ESTADO.md"), "w", encoding="utf-8", newline="") as f:
            f.write(FIXTURE)
        with open(os.path.join(self.d, "placar.csv"), "w", encoding="utf-8", newline="") as f:
            f.write(",".join(L.COLUNAS) + "\n")

    def tearDown(self):
        shutil.rmtree(self.d, ignore_errors=True)

    def cmd(self, *args):
        buf = io.StringIO()
        with redirect_stdout(buf):
            try:
                rc = L.main(["--dir", self.d] + list(args))
            except SystemExit as e:
                rc = e.code if isinstance(e.code, int) else 2
                buf.write(str(e.code) if not isinstance(e.code, int) else "")
        return rc, buf.getvalue()

    def reg(self, ciclo, p, s, versao="F3", decisao="descartar", caso=None, mudanca="-"):
        return self.cmd("registrar", "--ciclo", str(ciclo), "--caso", caso or "caso%d" % ciclo, "--versao", versao,
                        "--problema", str(p), "--solucao", str(s), "--rodadas", "4", "--pedidos", "9",
                        "--mudanca", mudanca, "--decisao", decisao)


class TestRegistro(Base):
    def test_registrar_acrescenta_linha_e_historico(self):
        rc, out = self.reg(1, "88,5", 70)
        self.assertEqual(rc, 0)
        rows = L.ler_placar(self.d)
        self.assertEqual(len(rows), 1)
        self.assertEqual((rows[0]["problema_pct"], rows[0]["solucao_pct"], rows[0]["decisao"]), ("88.5", "70", "descartar"))
        est = ler_txt(os.path.join(self.d, "ESTADO.md"))
        self.assertIn("| 1 | caso1 | F3 | 88.5 | 70 | 4 | 9 | - | descartar |", est)
        self.assertIn("resto do arquivo", est)
        self.assertNotIn("(nenhum ciclo concluido)", est)

    def test_ciclo_duplicado_exige_substituir(self):
        self.reg(1, 80, 60)
        rc, out = self.reg(1, 90, 90)
        self.assertNotEqual(rc, 0)
        self.assertIn("ja registrado", out)
        rc, _ = self.cmd("registrar", "--ciclo", "1", "--caso", "x", "--versao", "F3", "--problema", "90", "--solucao", "90",
                         "--decisao", "nenhuma", "--substituir")
        self.assertEqual(rc, 0)
        self.assertEqual(len(L.ler_placar(self.d)), 1)
        self.assertEqual(L.ler_placar(self.d)[0]["problema_pct"], "90")

    def test_valores_invalidos_sao_recusados(self):
        rc, out = self.reg(1, 120, 50)
        self.assertNotEqual(rc, 0)
        rc, out = self.cmd("registrar", "--ciclo", "1", "--caso", "x", "--versao", "F3", "--problema", "50", "--solucao", "50", "--decisao", "talvez")
        self.assertNotEqual(rc, 0)
        self.assertEqual(L.ler_placar(self.d), [])


class TestParada(Base):
    def parar(self):
        rc, out = self.cmd("parada")
        return rc, out.splitlines()[0]

    def test_sem_dados_e_com_menos_de_3_ciclos_continua(self):
        rc, l1 = self.parar()
        self.assertEqual(rc, 0)
        self.assertTrue(l1.startswith("CONTINUAR"))
        self.reg(1, 100, 100)
        self.reg(2, 100, 100)
        rc, l1 = self.parar()
        self.assertEqual(rc, 0, "mesmo com 100% nao para antes de 3 ciclos validos")
        self.assertIn("faltam 1", l1)

    def test_meta_atingida_pela_media_das_ultimas_3(self):
        self.reg(1, 60, 50)       # fora da janela
        self.reg(2, 88, 78)
        self.reg(3, 92, 82)
        self.reg(4, 94, 80)       # medias: problema 91,3 ; solucao 80,0
        rc, l1 = self.parar()
        self.assertEqual(rc, 10)
        self.assertTrue(l1.startswith("PARAR | meta atingida"), l1)

    def test_media_abaixo_de_uma_das_metas_continua(self):
        self.reg(1, 95, 70)
        self.reg(2, 95, 70)
        self.reg(3, 95, 70)       # solucao 70 < 80
        rc, l1 = self.parar()
        self.assertEqual(rc, 0)
        self.assertIn("solucao 70%", l1)
        self.reg(4, 89, 100)      # janela 2,3,4: problema 93; solucao 80 -> para
        self.assertEqual(self.parar()[0], 10)

    def test_cinco_ciclos_param_mesmo_sem_meta(self):
        for c in range(1, 5):
            self.reg(c, 50, 40)
        self.assertEqual(self.parar()[0], 0)
        self.reg(5, 50, 40)
        rc, l1 = self.parar()
        self.assertEqual(rc, 10)
        self.assertIn("5 ciclos concluidos", l1)

    def test_ciclo_invalido_conta_como_gasto_mas_nao_entra_na_media(self):
        self.reg(1, 95, 90)
        self.reg(2, 95, 90)
        self.cmd("registrar", "--ciclo", "3", "--caso", "x", "--versao", "F3", "--decisao", "invalido")
        rc, l1 = self.parar()
        self.assertEqual(rc, 0, "so 2 avaliacoes validas")
        self.assertIn("faltam 1", l1)
        self.reg(4, 95, 90)
        self.assertEqual(self.parar()[0], 10)
        info = L.calcular_parada(L.ler_placar(self.d))
        self.assertEqual(info["ciclos"], 4)
        self.assertEqual(info["validos"], 3)

    def test_versao_mudou_na_janela_exige_ultima_na_meta(self):
        self.reg(1, 100, 100, versao="F3")
        self.reg(2, 100, 100, versao="F3")
        self.reg(3, 85, 75, versao="F4")   # media 95 / 91,7; ultima (versao vigente) abaixo da meta
        rc, l1 = self.parar()
        self.assertEqual(rc, 0, l1)
        self.assertIn("versao mudou", l1)
        self.reg(4, 92, 82, versao="F4")   # janela 2,3,4: media 92,3 / 85,7 ; ultima na meta
        self.assertEqual(self.parar()[0], 10)

    def test_mesma_versao_nao_exige_ultima(self):
        self.reg(1, 100, 100)
        self.reg(2, 100, 100)
        self.reg(3, 80, 70)               # media 93,3 / 90 ; mesma versao -> vale a media
        self.assertEqual(self.parar()[0], 10)


class TestAvancarEEstado(Base):
    def test_estado_imprime_proxima_acao(self):
        rc, out = self.cmd("estado")
        self.assertEqual(rc, 0)
        self.assertIn("CICLO 1/5", out)
        self.assertIn("PROXIMA ACAO", out)
        self.assertIn("therac-25", out)
        self.assertIn("CONTINUAR", out)

    def test_avancar_passos_e_proximo_ciclo_usa_a_fila(self):
        for esperado in range(2, 8):
            rc, out = self.cmd("avancar", "--acao", "fez o passo %d" % (esperado - 1))
            self.assertEqual(rc, 0)
            self.assertIn("passo %d" % esperado, out)
        self.reg(1, 80, 70)
        rc, out = self.cmd("avancar")          # passo 7 -> ciclo 2
        self.assertIn("ciclo 2 passo 1", out)
        self.assertIn("caso=vw-dieselgate-2014", out)
        _, kv, _ = L.ler_estado(self.d)
        self.assertIn("vw-dieselgate-2014", kv["proxima_acao"])
        self.assertIn("32-A", kv["proxima_acao"], "par do harness = 30 + ciclo")
        self.assertEqual(kv["status"], "EM-ANDAMENTO")

    def test_avancar_apos_passo_7_com_parada_marca_parado(self):
        for c in (1, 2, 3):
            self.reg(c, 95, 90)
        self.cmd("avancar", "--passo", "7")
        rc, out = self.cmd("avancar")
        _, kv, _ = L.ler_estado(self.d)
        self.assertEqual(kv["status"], "PARADO")
        self.assertIn("meta atingida", kv["ultima_acao"])
        self.assertIn("Loop encerrado", kv["proxima_acao"])
        rc, out = self.cmd("avancar")
        self.assertIn("ja esta PARADO", out)

    def test_avancar_preserva_o_resto_do_arquivo_e_o_formato_do_bloco(self):
        antes = ler_txt(os.path.join(self.d, "ESTADO.md"))
        self.cmd("avancar", "--pendencias", "aguardando avaliador")
        depois = ler_txt(os.path.join(self.d, "ESTADO.md"))
        self.assertIn("pendencias: aguardando avaliador", depois)
        self.assertEqual(antes.split(L.M_FIM, 1)[1], depois.split(L.M_FIM, 1)[1])
        self.assertEqual(antes.split(L.M_INI, 1)[0], depois.split(L.M_INI, 1)[0])


class TestRealNaoPoluido(unittest.TestCase):
    def test_placar_real_tem_so_o_cabecalho_ou_linhas_validas(self):
        rows = L.ler_placar(os.path.join(RAIZ, "melhoria"))
        for r in rows:
            self.assertIn(r["decisao"], L.DECISOES)


if __name__ == "__main__":
    unittest.main()
