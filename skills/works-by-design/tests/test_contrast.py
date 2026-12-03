from pathlib import Path
import importlib.util
import json
import subprocess
import sys
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/check_contrast.py'
SPEC = importlib.util.spec_from_file_location('contrast', SCRIPT)
CONTRAST = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CONTRAST)


class ContrastTests(unittest.TestCase):
    def test_reference_extremes(self):
        self.assertEqual(CONTRAST.check('#000000', '#FFFFFF')['ratio'], 21)
        self.assertEqual(CONTRAST.check('#123456', '#123456')['ratio'], 1)

    def test_srgb_primary_luminance_reference(self):
        for color, expected in [('#FF0000', .2126), ('#00FF00', .7152), ('#0000FF', .0722)]:
            with self.subTest(color=color):
                self.assertAlmostEqual(CONTRAST.luminance(color), expected, places=10)

    def test_linearization_near_black(self):
        self.assertAlmostEqual(CONTRAST.luminance('#0A0A0A'), .003035269835488375, places=12)
        self.assertAlmostEqual(CONTRAST.luminance('#0B0B0B'), .003346535763899161, places=12)

    def test_threshold_without_rounding(self):
        failing = CONTRAST.check('#777777', '#FFFFFF')
        self.assertAlmostEqual(failing['ratio'], 4.478089453577214, places=10)
        self.assertEqual(failing['status'], 'FAIL')
        self.assertEqual(CONTRAST.check('#767676', '#FFFFFF')['status'], 'PASS')

    def test_custom_threshold_and_symmetry(self):
        self.assertEqual(CONTRAST.check('#777777', '#FFFFFF', 3)['status'], 'PASS')
        self.assertEqual(CONTRAST.check('#FFFFFF', '#777777')['ratio'], CONTRAST.check('#777777', '#FFFFFF')['ratio'])

    def test_rejects_unsupported_formats(self):
        for color in ['#FFFFFF80', '#FFF', 'red', 'color(display-p3 1 0 0)', 'oklch(65% .16 255)', '#GG0000']:
            with self.subTest(color=color), self.assertRaises(ValueError):
                CONTRAST.check(color, '#FFFFFF')

    def test_rejects_invalid_threshold(self):
        for threshold in [float('nan'), float('inf'), 0, 22, True, '4.5']:
            with self.subTest(threshold=threshold), self.assertRaises(ValueError):
                CONTRAST.check('#000000', '#FFFFFF', threshold)

    def test_cli_exit_statuses(self):
        for foreground, code in [('#000000', 0), ('#777777', 1), ('#00000080', 2)]:
            with self.subTest(foreground=foreground):
                run = subprocess.run([sys.executable, str(SCRIPT), foreground, '#FFFFFF'], capture_output=True, text=True)
                self.assertEqual(run.returncode, code)
                self.assertIn('status', json.loads(run.stdout))


if __name__ == '__main__':
    unittest.main()
