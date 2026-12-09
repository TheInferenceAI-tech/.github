from pathlib import Path
import urllib.request,hashlib,tarfile,io
url="https://github.com/gitleaks/gitleaks/releases/download/v8.30.1/gitleaks_8.30.1_linux_x64.tar.gz"
data=urllib.request.urlopen(url,timeout=60).read()
assert hashlib.sha256(data).hexdigest()=="551f6fc83ea457d62a0d98237cbad105af8d557003051f41f3e7ca7b3f2470eb", "Tool checksum mismatch"
with tarfile.open(fileobj=io.BytesIO(data)) as archive:
 member=archive.getmember("gitleaks")
 assert member.isfile()
 target=Path("/tmp/inferenceai-gitleaks")
 target.write_bytes(archive.extractfile(member).read())
 target.chmod(0o700)
