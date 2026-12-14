import hashlib,json,tempfile,subprocess,sys
from pathlib import Path
root=Path(__file__).resolve().parent
for name,digest in json.loads((root/'FROZEN.json').read_text()).items():assert hashlib.sha256((root/name).read_bytes()).hexdigest()==digest,name
with tempfile.TemporaryDirectory() as tmp:
 subprocess.run([sys.executable,str(root/'study.py'),tmp],check=True)
 assert (Path(tmp)/'results.json').read_bytes()==(root/'results/results.json').read_bytes()
rows=json.loads((root/'results/results.json').read_text())['rows']
for r in rows:
 if r['persistence']==.5:
  expected={'no-storage':1.,'always-switch':(r['horizon']-1)/r['horizon']}.get(r['policy'])
  if expected is not None:assert abs(expected-r['sequence_bits_per_step'])<1e-10
  if r['policy']=='always-switch':assert abs(r['snapshot_bits_per_step'])<1e-10
assert (root/'site/results.json').read_bytes()==(root/'results/results.json').read_bytes()
for name,digest in json.loads((root/'WEBSITE_RELEASE.json').read_text()).items():assert hashlib.sha256((root/name).read_bytes()).hexdigest()==digest,name
print('Frozen science, fresh reproduction, deterministic identities and website projection passed.')
