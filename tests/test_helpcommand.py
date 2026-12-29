import io
import runpy
import sys
import unittest
from pathlib import Path
from unittest.mock import Mock, patch


class TestHelpCommand(unittest.TestCase):
    def run_help(self, *args):
        src = Path(__file__).resolve().parents[1] / 'src'
        output = io.StringIO()
        with patch.object(sys, 'path', [str(src)] + sys.path), \
                patch.dict(sys.modules, yaml=Mock(), logginghelper=Mock()), \
                patch.object(sys, 'argv', ['ptxttools', *args]), \
                patch.object(sys, 'stdin', None), patch.object(sys, 'stdout', output), \
                patch.object(output, 'close'), self.assertRaises(SystemExit) as result:
            runpy.run_path(str(src / '__main__.py'), run_name='__main__')
        self.assertEqual(result.exception.code, 0)
        return output.getvalue()

    def test_help_lists_commands_and_options_without_reading_input(self):
        output = self.run_help('help', '-i', 'unused.txt')
        self.assertIn('Usage', output)
        for name in ('align', 'countlines', 'formattimesheet', 'htmltomarkdown',
                     'prefixlines', 'sort', 'tabulate', 'version', 'help'):
            self.assertIn(name, output)
        self.assertIn('--input', output)
        self.assertIn('--output', output)

    def test_help_aliases(self):
        expected = self.run_help('help')
        for alias in ('HELP', '-h', '--help'):
            with self.subTest(alias=alias):
                self.assertEqual(expected, self.run_help(alias))
