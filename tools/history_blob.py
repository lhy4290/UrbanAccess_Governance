"""Read an explicitly pinned, project-local historical evidence blob."""
import hashlib
import re
import subprocess
from pathlib import Path

def historical_bytes(root, locator, digest):
    match = re.fullmatch(r'git/([0-9a-f]{40})/((?:(?:portfolio|dashboard|research_web|docs/T085|docs/T088)/[A-Za-z0-9_./-]+|PUBLICATION[.]md|README[.]md|UrbanAccess-CSL-local[.]zip|tools/(?:history_blob|check_reader|check_atlas|check_gestures|check_planar|check_language)[.]py))',locator)
    if not match or any(part in ('','.','..') for part in match[2].split('/')):
        raise ValueError('Invalid historical evidence path')
    if not (Path(root)/'.git').exists():
        raise ValueError('Full local repository required for historical evidence')
    result = subprocess.run(['git','--no-replace-objects','cat-file','blob',match[1]+':'+match[2]],
                            cwd=root,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    if result.returncode:
        raise ValueError('Missing historical evidence blob')
    if hashlib.sha256(result.stdout).hexdigest()!=digest:
        raise ValueError('Historical evidence SHA-256 mismatch')
    return result.stdout

