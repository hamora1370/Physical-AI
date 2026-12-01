import importlib.util
import math
from pathlib import Path
import unittest


MODULE = Path(__file__).resolve().parents[1] / "exercises" / "01_robot_math" / "scara_ik_analytic.py"
spec = importlib.util.spec_from_file_location("ik_2r", MODULE)
ik_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ik_module)
ik_2r = ik_module.ik_2r

MODULE = Path(__file__).resolve().parents[1] / "exercises" / "01_robot_math" / "scara_fk_practice.py"
spec = importlib.util.spec_from_file_location("fk_scara_2r", MODULE)
fk_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fk_module)
fk_2r = fk_module.fk_scara_2r

class TestScaraIK(unittest.TestCase):

    def test_ik_fk_roundtrip(self):
        q1, q2 = ik_2r(0.14, 0.12, "up")
        x, y = fk_2r(q1, q2)
        self.assertAlmostEqual(x, 0.14, places=6)
        self.assertAlmostEqual(y, 0.12, places=6)

if __name__ == "__main__":
    unittest.main()