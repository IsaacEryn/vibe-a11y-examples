#!/usr/bin/env python3
"""영어판 실습 폴더를 zip으로 묶는다. 다시 돌려도 같은 바이트가 나오게 파일 시각과 권한을 고정한다.

  book/vibe-a11y/en/ch25/start/ -> en/ch25/start.zip
  book/vibe-a11y/en/ch26/site/  -> en/ch26/site.zip

한국어판 zip(ch25/start.zip, ch26/site.zip)은 이 스크립트가 건드리지 않는다.
zip 안의 경로는 한국어판과 같이 폴더 이름 없이 바로 시작한다.

사용: python3 scripts/build-zips.py
"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EN = ROOT / 'book' / 'vibe-a11y' / 'en'
STAMP = (2026, 12, 16, 0, 0, 0)
TARGETS = [('ch25/start', 'ch25/start.zip'), ('ch26/site', 'ch26/site.zip')]


def entry(name, is_dir=False):
    info = zipfile.ZipInfo(name, date_time=STAMP)
    info.create_system = 3  # Unix
    info.external_attr = ((0o40755 if is_dir else 0o100644) << 16) | (0x10 if is_dir else 0)
    info.compress_type = zipfile.ZIP_STORED if is_dir else zipfile.ZIP_DEFLATED
    return info


def build(src_rel, dst_rel):
    src, dst = EN / src_rel, EN / dst_rel
    paths = sorted(p for p in src.rglob('*') if p.name != '.DS_Store')
    with zipfile.ZipFile(dst, 'w') as z:
        for p in paths:
            rel = p.relative_to(src).as_posix()
            if p.is_dir():
                z.writestr(entry(rel + '/', is_dir=True), b'')
            else:
                z.writestr(entry(rel), p.read_bytes(), compresslevel=9)
    return len(paths)


if __name__ == '__main__':
    for s, d in TARGETS:
        print(f'en/{d} — {build(s, d)}항목')
