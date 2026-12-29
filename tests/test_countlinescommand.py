import unittest

import src.countlinescommand as countlinescommand

class TestCountLinesCommand(unittest.TestCase):
    def test_echoes_lines_and_reports_count(self):
        command = countlinescommand.CountLinesCommand()
        command.begin()
        self.assertEqual(command.process('first'), 'first')
        self.assertEqual(command.process('second'), 'second')
        self.assertEqual(command.end(), 2)

if __name__ == '__main__':
    unittest.main()

