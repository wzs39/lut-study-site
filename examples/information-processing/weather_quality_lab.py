"""Offline teaching lab. All observations are synthetic, not measured weather.

Run: python weather_quality_lab.py --output lab-output
Requires matplotlib. Raw input is never overwritten.
The range [-50, 50] is a teaching rule, not a verified sensor specification.
"""
import argparse
import csv
from datetime import date
import json
import math
from pathlib import Path
import statistics


def clean(rows):
    """Keep one exact duplicate; quarantine conflicting duplicates as a group.

    Each observation key is (station, date). No missing-value imputation.
    Return clean rows and an audit trail retaining every input row.
    """
    groups = {}
    for index, row in enumerate(rows, start=2):
        key = (row['station'], row['date'])
        groups.setdefault(key, []).append((index, row))
    accepted, audit = [], []
    for key, group in groups.items():
        if len({r['temperature_c'] for _, r in group}) > 1:
            audit.extend({'csv_line': i, **r, 'status': 'conflicting_key'} for i, r in group)
            continue
        for index, row in group[1:]:
            audit.append({'csv_line': index, **row, 'status': 'exact_duplicate'})
        index, row = group[0]
        reason = 'accepted'
        try:
            date.fromisoformat(row['date'])
            if not row['station'].strip():
                reason = 'missing_station'
            elif not row['temperature_c'].strip():
                reason = 'missing_temperature'
            else:
                value = float(row['temperature_c'])
                if not math.isfinite(value) or not -50 <= value <= 50:
                    reason = 'invalid_temperature'
        except ValueError:
            reason = 'invalid_date_or_number'
        if reason == 'accepted':
            accepted.append({**row, 'temperature_c': value})
        audit.append({'csv_line': index, **row, 'status': reason})
    return sorted(accepted, key=lambda r: (r['station'], r['date'])), sorted(audit, key=lambda r: r['csv_line'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path('lab-output'))
    args = parser.parse_args()
    source = Path(__file__).with_name('synthetic-weather.csv')
    with source.open(encoding='utf-8', newline='') as handle:
        rows = list(csv.DictReader(handle))
    accepted, audit = clean(rows)
    args.output.mkdir(parents=True, exist_ok=True)
    with (args.output / 'clean.csv').open('w', encoding='utf-8', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=['station', 'date', 'temperature_c'])
        writer.writeheader(); writer.writerows(accepted)
    (args.output / 'audit.json').write_text(json.dumps(audit, indent=2), encoding='utf-8')
    stations = sorted({r['station'] for r in accepted})
    by_station = {s: [r['temperature_c'] for r in accepted if r['station'] == s] for s in stations}
    summary = {'synthetic': True, 'raw_rows': len(rows), 'accepted_rows': len(accepted),
               'observational_unit': 'one station on one date',
               'means_c': {s: statistics.mean(values) for s, values in by_station.items()},
               'limitations': 'Tiny synthetic sample; no population or causal inference. Missing values are not zero.'}
    (args.output / 'summary.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    figures = []
    fig, ax = plt.subplots(figsize=(8, 4), layout='constrained')
    for station in stations:
        # Retain gaps: no line may silently bridge an excluded date.
        dates = sorted({r['date'] for r in rows if r['station'] == station})
        values = {r['date']: r['temperature_c'] for r in accepted if r['station'] == station}
        ax.plot([date.fromisoformat(d) for d in dates], [values.get(d, math.nan) for d in dates], marker='o', label=station)
    ax.set(title='SYNTHETIC: temperature by date (gaps retained)', ylabel='Temperature (deg C)', xlabel='Date')
    ax.legend(); fig.autofmt_xdate(); figures.append(('time-series', fig))
    fig, ax = plt.subplots(figsize=(8, 4), layout='constrained')
    ax.hist([r['temperature_c'] for r in accepted], bins=[10, 12, 14, 16], edgecolor='white')
    ax.set(title='SYNTHETIC: distribution of accepted values', xlabel='Temperature (deg C)', ylabel='Observation count')
    figures.append(('histogram', fig))
    fig, ax = plt.subplots(figsize=(8, 4), layout='constrained')
    ax.boxplot(list(by_station.values()), tick_labels=stations)
    for i, values in enumerate(by_station.values(), start=1):
        ax.scatter([i] * len(values), values, zorder=3)
    ax.set(title='SYNTHETIC: station groups (all 3 points shown)', xlabel='Synthetic station', ylabel='Temperature (deg C)')
    figures.append(('boxplot', fig))
    for name, fig in figures:
        fig.savefig(args.output / (name + '.png'), dpi=160)
        fig.savefig(args.output / (name + '.svg'))
        plt.close(fig)
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
