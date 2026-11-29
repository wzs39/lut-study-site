import csv
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / 'examples/information-processing/weather_quality_lab.py'
SPEC = importlib.util.spec_from_file_location('weather_quality_lab', SCRIPT)
LAB = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(LAB)


class WeatherQualityLabTests(unittest.TestCase):
    def test_repeated_key_conflict_is_quarantined_without_arbitrary_selection(self):
        rows = [
            {'station':'A', 'date':'2026-01-01', 'temperature_c':'1'},
            {'station':'A', 'date':'2026-01-01', 'temperature_c':'2'},
        ]
        clean, audit = LAB.clean(rows)
        self.assertEqual(clean, [])
        self.assertEqual([row['status'] for row in audit], ['conflicting_key', 'conflicting_key'])

    def test_only_finite_inclusive_range_values_are_accepted(self):
        values = ['-50', '50', '-50.01', '50.01', 'nan', 'inf', '', 'nope']
        rows = [{'station':'A', 'date':'2026-01-%02d' % (index+1), 'temperature_c':value}
                for index, value in enumerate(values)]
        clean, audit = LAB.clean(rows)
        self.assertEqual([row['temperature_c'] for row in clean], [-50.0, 50.0])
        self.assertEqual(len(audit), len(rows))

    def test_published_offline_bundle_reproduces_expected_counts_and_outputs(self):
        with tempfile.TemporaryDirectory() as directory:
            with (SCRIPT.parent / 'synthetic-weather.csv').open(encoding='utf-8', newline='') as source:
                raw = list(csv.DictReader(source))
            clean, audit = LAB.clean(raw)
            self.assertEqual((9, 6), (len(raw), len(clean)))
            self.assertEqual({'exact_duplicate', 'accepted', 'missing_temperature', 'invalid_temperature'},
                             {row['status'] for row in audit})
            means = {station: sum(row['temperature_c'] for row in clean if row['station'] == station) /
                     sum(row['station'] == station for row in clean) for station in ['station_A','station_B']}
            self.assertAlmostEqual(means['station_A'], 34/3)
            self.assertAlmostEqual(means['station_B'], 41/3)
            from subprocess import run
            result = run(['python', str(SCRIPT), '--output', directory], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            for name in ['clean.csv','audit.json','summary.json','time-series.png','histogram.png','boxplot.png']:
                self.assertTrue((Path(directory) / name).is_file(), name)
            summary = json.loads((Path(directory) / 'summary.json').read_text(encoding='utf-8'))
            self.assertTrue(summary['synthetic'])
            self.assertEqual(summary['accepted_rows'], 6)


if __name__ == '__main__':
    unittest.main()
