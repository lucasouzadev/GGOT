"""Run the approved Maven distribution after verifying its SHA-512."""
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.request import urlopen
from zipfile import ZipFile

VERSION = "3.9.16"
NAME = f"apache-maven-{VERSION}"
ARCHIVE = f"{NAME}-bin.zip"
URL = f"https://archive.apache.org/dist/maven/maven-3/{VERSION}/binaries/{ARCHIVE}"
SHA512 = (
    "ed41650d42485cfc243fad22158caf9cbb5dc408ce7a09ddb94dd42a019de929ca43"
    "065bfa450612cf12bf78b5cafa3884b96c090de326ff590448c933454af3"
)

def main():
    with TemporaryDirectory(prefix="ggot-maven-") as tmp:
        directory = Path(tmp)
        archive = directory / ARCHIVE
        with urlopen(URL, timeout=60) as response, archive.open("wb") as stream:
            shutil.copyfileobj(response, stream)
        with archive.open("rb") as stream:
            if hashlib.file_digest(stream, "sha512").hexdigest() != SHA512:
                raise SystemExit("Maven distribution SHA-512 mismatch")
        with ZipFile(archive) as bundle:
            bundle.extractall(directory)
        executable = directory / NAME / "bin" / "mvn"
        executable.chmod(0o755)
        project = Path(__file__).resolve().parents[2]
        return subprocess.run([str(executable), *sys.argv[1:]], cwd=project).returncode

if __name__ == "__main__":
    raise SystemExit(main())
