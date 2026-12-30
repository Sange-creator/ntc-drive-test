"""Optional independent input check using Poppler's pdftotext."""
import hashlib
import re
import subprocess
import sys
from pathlib import Path
from analyze import read_counts

pdf = Path(sys.argv[1]).resolve()
if hashlib.sha256(pdf.read_bytes()).hexdigest() != '76f5c8ca8568c86382200299ca02ab49079b7df40c73d56ee8b8bfce134cd4fd':
    raise SystemExit('Different PDF version. Review the source before comparing.')


def page(number):
    return subprocess.check_output(['pdftotext', '-layout', '-f', str(number),
                                    '-l', str(number), str(pdf), '-'], text=True)


def check(name, matches):
    values = [tuple(int(x.replace(',', '')) for x in row) for row in matches]
    if not values or values != read_counts(name):
        raise SystemExit(f'Check {name} against the PDF: {values}')
    print(name, 'matches the source counts')


check('handovers.csv', re.findall(r'HO Success Rate\s+98\.81\s+%\s+([\d,]+)\s+([\d,]+)', page(4)))
check('rsrp.csv', re.findall(r'\[(-\d+),\s*(-\d+)\]\s+([\d,]+)', page(7).split('4G Coverage (RSRP)')[1]))
