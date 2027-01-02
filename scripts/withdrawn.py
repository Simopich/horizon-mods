"""Set aside the withdrawn entry in the runner's checkout before listing packages.

Review still sees the original entry. The checker refuses both deleting a project
and building an entry with no versions. Keep its revocation in the published index.
"""
import hashlib
import os
import pathlib
import shutil
import sys
import tomllib


# Only the nine versions in the entry withdrawn in PR #4174 may go without their files.
project = "wynncraft_all_in_one"
entry_sha256 = "459cfb3802e98e180c7e04aeacf769f5102ce21bf75c693776f72c7f1ed9f9e3"
root = pathlib.Path(sys.argv[1])
entry = root / "mods" / f"{project}.toml"
if hashlib.sha256(entry.read_bytes()).hexdigest() != entry_sha256:
    sys.exit(f"{project}: withdrawn entry changed, review its packages before publishing")
revoked = tomllib.loads((root / "revoked.toml").read_text(encoding="utf-8"))["revoked"]
if not any(r["id"] == project and "sha256" not in r for r in revoked):
    sys.exit(f"{project}: withdrawal requires a project-wide revocation")
shutil.move(entry, os.environ["RUNNER_TEMP"])
