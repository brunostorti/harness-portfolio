import io
import unittest
from contextlib import redirect_stdout

from harness import check_provenance, check_readme, evaluate, main

class Tests(unittest.TestCase):
    def test_fixture(self):
        with redirect_stdout(io.StringIO()) as handle:
            self.assertEqual(main(["exemplo", "--approve-local"]), 0)
        self.assertIn("OK · README", handle.getvalue())
        self.assertIn("OK · Proveniência", handle.getvalue())

    def test_partial_readme(self):
        self.assertFalse(check_readme("# Problema\n## Limites")[0])

    def test_public_missing_license(self):
        self.assertFalse(check_provenance('{"kind":"public","source":"https://example.org"}')[0])

    def test_wrong_schema(self):
        self.assertFalse(check_provenance('{"kind":[] }')[0])

    def test_parse_error(self):
        rows = evaluate([("Proveniência", "provenance.json", lambda: check_provenance("{"))])
        self.assertFalse(rows[0][1])

if __name__ == "__main__":
    unittest.main()
