from pathlib import Path
import importlib.util,sys,tempfile,unittest
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'));import install_skill
class InstallSafety(unittest.TestCase):
 def test_existing_destination_preserved(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t)/'existing';p.mkdir();(p/'user.txt').write_text('user data')
   self.assertRaises(ValueError,install_skill.install,ROOT,p);self.assertEqual((p/'user.txt').read_text(),'user data')
 def test_install_records_actual_payload_identity(self):
  import json
  from skill_identity import identity
  with tempfile.TemporaryDirectory() as t:
   p=Path(t)/'installed';install_skill.install(ROOT,p)
   receipt=json.loads((p/'INSTALLATION_RECEIPT.json').read_text())
   self.assertEqual(receipt['source']['payload_sha256'],identity(p)['payload_sha256'])
if __name__=='__main__':unittest.main()
