import copy,json,subprocess,sys,tempfile,unittest
from pathlib import Path
from core import audit
ROOT=Path(__file__).resolve().parent
EX=json.loads((ROOT/"example.json").read_text())
CASES=json.loads('[["within", {}, false], ["strict", {"max_reuse_fraction": 0.1}, true], ["exact_only", {"distance": 0}, false], ["empty_archive", {"archive": []}, false], ["all_reused", {"shots": [{"hash": "0000000000000000", "duration_ms": 1}]}, true], ["boundary", {"max_reuse_fraction": 0.2}, false]]')
INVALID=json.loads('[{"shots": []}, {"archive": ["bad"]}]')
FIELD='needs_review'
class AuditTests(unittest.TestCase):
    def test_valid_cases(self):
        for name,patch,expected in CASES:
            with self.subTest(name=name):
                obj=copy.deepcopy(EX); obj.update(patch)
                self.assertEqual(audit(obj)[FIELD],expected)
    def test_invalid_cases(self):
        for patch in INVALID:
            with self.subTest(patch=patch):
                obj=copy.deepcopy(EX); obj.update(patch)
                with self.assertRaises((ValueError,KeyError,TypeError)):
                    audit(obj)
    def test_deterministic_no_mutation(self):
        obj=copy.deepcopy(EX); result=audit(obj)
        self.assertEqual(obj,EX);self.assertEqual(result,audit(obj))
    def test_cli(self):
        p=subprocess.run([sys.executable,str(ROOT/"tool.py"),str(ROOT/"example.json")],capture_output=True,text=True,check=True)
        self.assertEqual(json.loads(p.stdout),audit(EX))
    def test_cli_invalid(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"invalid.json";path.write_text("[]")
            p=subprocess.run([sys.executable,str(ROOT/"tool.py"),str(path)],capture_output=True,text=True)
            self.assertEqual(p.returncode,2)

def _case_0(self):
    obj=copy.deepcopy(EX); obj.update(CASES[0][1]); self.assertEqual(audit(obj)[FIELD],CASES[0][2])
AuditTests.test_case_within = _case_0
def _case_1(self):
    obj=copy.deepcopy(EX); obj.update(CASES[1][1]); self.assertEqual(audit(obj)[FIELD],CASES[1][2])
AuditTests.test_case_strict = _case_1
def _case_2(self):
    obj=copy.deepcopy(EX); obj.update(CASES[2][1]); self.assertEqual(audit(obj)[FIELD],CASES[2][2])
AuditTests.test_case_exact_only = _case_2
def _case_3(self):
    obj=copy.deepcopy(EX); obj.update(CASES[3][1]); self.assertEqual(audit(obj)[FIELD],CASES[3][2])
AuditTests.test_case_empty_archive = _case_3
def _case_4(self):
    obj=copy.deepcopy(EX); obj.update(CASES[4][1]); self.assertEqual(audit(obj)[FIELD],CASES[4][2])
AuditTests.test_case_all_reused = _case_4
def _case_5(self):
    obj=copy.deepcopy(EX); obj.update(CASES[5][1]); self.assertEqual(audit(obj)[FIELD],CASES[5][2])
AuditTests.test_case_boundary = _case_5
