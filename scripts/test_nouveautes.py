import tempfile
import unittest
from unittest import mock
from pathlib import Path

import importlib.util

spec = importlib.util.spec_from_file_location("nouveautes", Path(__file__).with_name("nouveautes.py"))
nouveautes = importlib.util.module_from_spec(spec)
spec.loader.exec_module(nouveautes)


def note(date, tag):
    return (
        f"---\ntype: nouveautes\nauteur: x\ndate: {date}\n---\nIntro\n\n"
        f"## Pour les cliniques\n- Clinique {tag}\n\n## Interne\n- Interne {tag}\n\n"
        f"## Corrections\n- Correction {tag}\n"
    )


class TestNouveautes(unittest.TestCase):
    def test_brouillon(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            cerveau = d / "cerveau"
            cerveau.mkdir()
            (cerveau / "2026-12-01.md").write_text(note("2026-12-01", "ancienne"), encoding="utf-8")
            (cerveau / "2026-12-10.md").write_text(note("2026-12-10", "recente"), encoding="utf-8")
            (cerveau / "autre.md").write_text("---\ntype: log\ndate: 2026-12-20\n---\n## Pour les cliniques\n- x\n", encoding="utf-8")
            fiche = d / "nouveautes.md"
            fiche.write_text("# T\n<!-- a-jour-au: 2026-12-07 -->\n", encoding="utf-8")
            sortie = d / "out" / "brouillon.md"
            self.assertEqual(
                nouveautes.main(["--cerveau", str(cerveau), "--sortie", str(sortie), "--fiche", str(fiche)]), 0
            )
            txt = sortie.read_text(encoding="utf-8")
            self.assertIn("Clinique recente", txt)
            self.assertIn("Correction recente", txt)
            self.assertNotIn("ancienne", txt)
            self.assertNotIn("Interne", txt)
            self.assertNotIn("## Interne", txt)
            self.assertIn("ATTENTION", txt)
            self.assertIn("2026-12-07", txt)
            self.assertNotIn("Intro", txt)

    def test_date_explicite(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / "n.md").write_text(note("2026-12-01", "a"), encoding="utf-8")
            sortie = d / "o.md"
            fiche = d / "f.md"
            fiche.write_text("<!-- a-jour-au: 2026-12-07 -->", encoding="utf-8")
            nouveautes.main(["--cerveau", str(d), "--depuis", "2026-11-01", "--sortie", str(sortie), "--fiche", str(fiche)])
            self.assertIn("Clinique a", sortie.read_text(encoding="utf-8"))

    def test_defaut_hors_depot_et_fiche_inchangee(self):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as h:
            d = Path(d)
            (d / "n.md").write_text(note("2026-12-10", "x"), encoding="utf-8")
            avant = nouveautes.FICHE.read_bytes()
            with mock.patch.object(Path, "home", return_value=Path(h)):
                nouveautes.main(["--cerveau", str(d), "--depuis", "2026-12-01"])
            attendu = Path(h) / "Projets" / "Autres" / "nm-tools" / f"copilot-{nouveautes.prochaine_version()}"
            self.assertTrue((attendu / "brouillon-nouveautes.md").is_file())
            self.assertFalse(Path(h).resolve().is_relative_to(nouveautes.RACINE))
            self.assertEqual(nouveautes.FICHE.read_bytes(), avant)

    def test_sortie_dans_le_depot_refusee(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(SystemExit):
                nouveautes.main(["--cerveau", d, "--depuis", "2026-12-01", "--sortie", str(nouveautes.RACINE / "x.md")])
            self.assertFalse((nouveautes.RACINE / "x.md").exists())

    def test_sans_dossier_message(self):
        with mock.patch.dict("os.environ", {}, clear=False):
            import os
            os.environ.pop("NM_NOUVEAUTES_DIR", None)
            with self.assertRaises(SystemExit) as e:
                nouveautes.main(["--depuis", "2026-12-01", "--sortie", "/tmp/nm-test-sortie.md"])
            self.assertIn("NM_NOUVEAUTES_DIR", str(e.exception))

    def test_note_du_jour_a_jour_au_incluse(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / "n.md").write_text(note("2026-12-07", "memejour"), encoding="utf-8")
            sortie = d / "o" / "o.md"
            nouveautes.main(["--cerveau", str(d), "--depuis", "2026-12-07", "--sortie", str(sortie)])
            self.assertIn("Clinique memejour", sortie.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
