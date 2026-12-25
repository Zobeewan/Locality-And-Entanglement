"""Build a portable archive, verify hashes and optionally run the extracted code."""
from pathlib import Path
import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT/'Localite_et_intrication_v8_compagnon.zip'
MANIFEST = ROOT/'MANIFEST.sha256'


def included_files():
    allowed_roots = {'code', 'figures', 'reports'}
    for path in sorted(ROOT.rglob('*')):
        if not path.is_file():
            continue
        relative = path.relative_to(ROOT)
        if any(part in ('_build', '__pycache__') for part in relative.parts):
            continue
        if path.suffix in ('.zip', '.pyc') or path == MANIFEST:
            continue
        if len(relative.parts) > 1 and relative.parts[0] not in allowed_roots:
            continue
        # Optional user-created historical output is not part of this release.
        if relative.parts[0] == 'reports' and len(relative.parts) != 2:
            continue
        yield path


def build():
    paths = list(included_files())
    manifest = ''.join(f'{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.relative_to(ROOT).as_posix()}\n'
                       for path in paths)
    MANIFEST.write_text(manifest, encoding='utf-8')
    with zipfile.ZipFile(ARCHIVE, 'w', compression=zipfile.ZIP_DEFLATED) as zf:
        for path in paths+[MANIFEST]:
            zf.write(path, 'Localite_et_intrication_v8/'+path.relative_to(ROOT).as_posix())
    return len(paths)


def check_archive(run_pdf=False):
    # Cleanup is restricted to this explicitly checked package-work directory.
    temporary_base = (ROOT/'_build/package_checks').resolve()
    temporary_base.mkdir(parents=True, exist_ok=True)
    if not temporary_base.is_relative_to(ROOT.resolve()):
        raise ValueError('Package-work directory escaped the workspace')
    with tempfile.TemporaryDirectory(prefix='release_', dir=temporary_base) as temporary:
        destination = Path(temporary).resolve()
        if destination.parent != temporary_base:
            raise ValueError('Temporary extraction is outside its intended parent')
        with zipfile.ZipFile(ARCHIVE) as zf:
            for name in zf.namelist():
                resolved = (destination/name).resolve()
                if not resolved.is_relative_to(destination):
                    raise ValueError(f'Unsafe archive member: {name}')
            zf.extractall(destination)
        package = destination/'Localite_et_intrication_v8'
        lines = (package/'MANIFEST.sha256').read_text(encoding='utf-8').splitlines()
        for line in lines:
            expected, name = line.split('  ', 1)
            if hashlib.sha256((package/name).read_bytes()).hexdigest() != expected:
                raise AssertionError(f'Hash mismatch: {name}')
        scripts = ['verify_v7_core.py', 'verify_v8.py']
        if run_pdf:
            scripts.append('build_v8.py')
        results = []
        for script in scripts:
            result = subprocess.run([sys.executable, str(package/'code'/script)],
                                    cwd=destination, text=True, capture_output=True)
            if result.returncode:
                raise RuntimeError(f'{script} failed:\n{result.stdout}\n{result.stderr}')
            results.append({'script': script, 'exit_code': result.returncode,
                            'output': result.stdout.strip().replace(str(package), '<extracted-package>')})
        return {'status': 'PASS', 'hashes_verified': len(lines),
                'executed_from_extracted_copy': results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--build-pdf', action='store_true', help='Also rebuild the PDF in the extracted copy')
    args = parser.parse_args()
    files = build()
    if args.check:
        report = check_archive(args.build_pdf)
        (ROOT/'reports/package_check.json').write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding='utf-8')
        files = build()  # Include the portable validation report in the delivered archive.
    print(json.dumps({'archive': str(ARCHIVE), 'files': files+1,
                      'bytes': ARCHIVE.stat().st_size,
                      'sha256': hashlib.sha256(ARCHIVE.read_bytes()).hexdigest(),
                      'checked': args.check}))


if __name__ == '__main__':
    main()
