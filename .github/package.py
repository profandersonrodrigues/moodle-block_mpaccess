"""Build the installable block from one committed Git tree."""
import hashlib
from pathlib import Path
import re
import subprocess
import sys
import zipfile


def git(*args):
    return subprocess.check_output(['git', *args])


out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
commit = git('rev-parse', 'HEAD').decode().strip()
manifest = git('show', commit + ':version.php').decode()
fields = dict(re.findall(r"\$plugin->(component|release)\s*=\s*'([^']+)'\s*;", manifest))
release = fields['release']
if fields['component'] != 'block_mpaccess' or not re.fullmatch(r'[0-9]+\.[0-9]+\.[0-9]+(?:-[a-z]+\.[0-9]+)?', release):
    raise ValueError('Unexpected Moodle component or release')
if '-' not in release and not re.search(r'\$plugin->maturity\s*=\s*MATURITY_STABLE\s*;', manifest):
    raise ValueError('Expected stable maturity for a stable release')
target = out / f'block_mpaccess-{release}.zip'
files = git('ls-tree', '-r', '--name-only', commit).decode().splitlines()
with zipfile.ZipFile(target, 'w') as archive:
    for name in files:
        path = Path(name)
        if path.parts[0] not in {'block_mpaccess.php', 'classes', 'db', 'lang', 'refunds.php', 'settings.php', 'version.php'}:
            continue
        if path.suffix not in {'.php', '.xml'} or any(part.startswith('.') for part in path.parts):
            continue
        entry = zipfile.ZipInfo('mpaccess/' + name)
        entry.external_attr = 0o100644 << 16
        archive.writestr(entry, git('show', commit + ':' + name), compress_type=zipfile.ZIP_DEFLATED)
    archive.writestr(zipfile.ZipInfo('mpaccess/LICENSE'), git('show', commit + ':LICENSE'))

with zipfile.ZipFile(target) as archive:
    required = {'LICENSE', 'block_mpaccess.php', 'version.php', 'refunds.php', 'settings.php',
                'classes/requests.php', 'classes/privacy/provider.php', 'classes/task/case_notice.php',
                'classes/task/confirm_refunds.php', 'db/install.xml', 'db/upgrade.php', 'db/access.php',
                'db/tasks.php', 'db/messages.php', 'lang/en/block_mpaccess.php', 'lang/pt_br/block_mpaccess.php'}
    missing = {'mpaccess/' + name for name in required} - set(archive.namelist())
    if missing or archive.testzip():
        raise ValueError(f'Invalid archive, missing {sorted(missing)}')
checksum = hashlib.sha256(target.read_bytes()).hexdigest() + '  ' + target.name + '\n'
(out / (target.name + '.sha256')).write_text(checksum)
(out / 'SHA256SUMS').write_text(checksum)
print(checksum.strip())
