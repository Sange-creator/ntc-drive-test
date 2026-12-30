"""Recalculate two published drive-test metrics with Python 3.9+."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read_counts(name):
    with (ROOT / 'data' / name).open(newline='') as f:
        reader = csv.reader(f)
        next(reader)
        return [tuple(map(int, row)) for row in reader]


def ratio(good, total):
    if total <= 0 or not 0 <= good <= total:
        raise ValueError('Expected 0 <= numerator <= positive denominator')
    return 100 * good / total


def coverage(bins, threshold):
    # A threshold inside a bin would require the unpublished individual readings.
    if not bins or threshold not in [lo for lo, hi, n in bins]:
        raise ValueError('Choose a published lower bin edge')
    previous = bins[0][0]
    for lo, hi, count in bins:
        if lo != previous or hi <= lo or count < 0:
            raise ValueError('Check bin order, boundaries and counts')
        previous = hi
    good = sum(n for lo, hi, n in bins if lo >= threshold)
    return good, sum(n for lo, hi, n in bins)


def main():
    bins = read_counts('rsrp.csv')
    [(ok, failed)] = read_counts('handovers.csv')
    rows = []
    for edge in (-105, -95, -87, -77):
        good, total = coverage(bins, edge)
        rows.append((f'RSRP split at {edge} dBm', good, total, ratio(good, total)))
    rows.append(('Handover success', ok, ok + failed, ratio(ok, ok + failed)))
    out = ROOT / 'results'
    out.mkdir(exist_ok=True)
    with (out / 'metrics.csv').open('w', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(['metric', 'numerator', 'denominator', 'percent'])
        for title, good, total, pct in rows:
            print(f'{title:25} {good:6,} / {total:6,}   {pct:6.2f}%')
            writer.writerow([title, good, total, f'{pct:.2f}'])

    # One bar per reported bin. Width represents sample share, not dBm span.
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 355">',
           '<rect width="780" height="355" fill="#102338" rx="14"/>',
           '<g font-family="sans-serif" fill="#eff6ff" font-size="16">',
           '<text x="28" y="40" font-size="23" font-weight="bold">Nepal Telecom  /  4G signal strength</text>',
           '<text x="28" y="69">Kathmandu Valley  ·  September 2026  ·  Share of sampled readings</text>']
    for i, (lo, hi, n) in enumerate(bins):
        pct = ratio(n, rows[0][2])
        y = 109 + 43*i
        color = '#ffc477' if lo < -95 else '#54d7c5'
        svg.extend([f'<text x="28" y="{y}">{lo} to {hi} dBm</text>',
                    f'<rect x="190" y="{y-15}" width="{pct*12}" height="18" rx="3" fill="{color}"/>',
                    f'<text x="595" y="{y}">{n:,}</text>',
                    f'<text x="750" text-anchor="end" y="{y}">{pct:.2f}%</text>'])
    svg.append('<text x="28" y="330" fill="#bcd0df">NTA §5.1.4.3  ·  Orange marks the two bins on the weaker side of −95 dBm.</text></g></svg>')
    (out / 'coverage.svg').write_text('\n'.join(svg) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
