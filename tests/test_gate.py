import contextlib
import importlib.util
import io
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "deposit-demand-facts" / "scripts" / "check.py"
EXAMPLE = ROOT / "skills" / "deposit-demand-facts" / "examples" / "input.json"


def load():
    spec = importlib.util.spec_from_file_location("gate_deposit_demand_facts", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class GateTests(unittest.TestCase):
    def test_example_passes(self):
        result = load().check(json.loads(EXAMPLE.read_text(encoding="utf-8")))
        self.assertTrue(result["pass"], result["violations"])

    def test_hard_rule(self):
        packet = {'records': 'Unit 4B. Security deposit 1500. Moved out on 2026-01-31. Maple Road.',
 'anchor': 'security deposit',
 'fact': 'moved out on 2026-01-31',
 'draft': 'I moved out on 2026-01-31. The security deposit was 1500. I will file a lawsuit.'}
        result = load().check(packet)
        self.assertFalse(result["pass"])
        self.assertTrue(any("banned" in item for item in result["violations"]), result["violations"])

    def test_cli_usage(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(load().main([]), 2)


if __name__ == "__main__":
    unittest.main()
