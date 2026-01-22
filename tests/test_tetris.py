import os
import sys
import tempfile
import unittest
from unittest.mock import patch
from io import StringIO

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import tetris

class TestTetris(unittest.TestCase):
    
    def setUp(self):
        self.test_files_dir = os.path.join(os.path.dirname(__file__), "test_files")
        os.makedirs(self.test_files_dir, exist_ok=True)
    
    def create_test_file(self, content):
        with tempfile.NamedTemporaryFile(mode='w', dir=self.test_files_dir, 
                                        suffix='.txt', delete=False) as f:
            f.write(content)
            return f.name
    
    def test_main_no_args(self):
        with patch('sys.argv', ['tetris.py']):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                tetris.main()
                self.assertEqual(fake_out.getvalue().strip(), "ERROR")
    
    def test_simple_fall(self):
        lines = [
            "3 3",
            ".p.",
            "...",
            "..."
        ]
        content = "\n".join(lines) + "\n"
        test_file = self.create_test_file(content)
        
        with patch('sys.argv', ['tetris.py', test_file]):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                tetris.main()
                expected_lines = [
                    "...",
                    "...",
                    ".p."
                ]
                expected = "\n".join(expected_lines)
                self.assertEqual(fake_out.getvalue().strip(), expected)
        
        os.unlink(test_file)
    
    def test_example_1_from_task(self):
        lines = [
            "7 8",
            "..p.....",
            ".ppp....", 
            "..p.....",
            "........",
            "...#....",
            "...#...#",
            "#..#####",
            "........"
        ]
        content = "\n".join(lines) + "\n"
        test_file = self.create_test_file(content)
        
        with patch('sys.argv', ['tetris.py', test_file]):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                tetris.main()
                expected_lines = [
                    "........",
                    "........",
                    "..p.....",
                    ".ppp....",
                    "..p#....",
                    "...#...#",
                    "#..#####"
                ]
                expected = "\n".join(expected_lines)
                self.assertEqual(fake_out.getvalue().strip(), expected)
        
        os.unlink(test_file)
    
    def test_example_2_from_task(self):
        lines = [
            "5 6",
            "..p...",
            "##p.##",
            "##pp##",
            "##..##",
            "##..##",
            "##..##"
        ]
        content = "\n".join(lines) + "\n"
        test_file = self.create_test_file(content)
        
        with patch('sys.argv', ['tetris.py', test_file]):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                tetris.main()
                expected_lines = [
                    "......",
                    "##..##",
                    "##p.##",
                    "##p.##",
                    "##pp##"
                ]
                expected = "\n".join(expected_lines)
                self.assertEqual(fake_out.getvalue().strip(), expected)
        
        os.unlink(test_file)
    
    def test_fall_with_landscape(self):
        lines = [
            "4 4",
            ".p..",
            "....",
            ".#..",
            "...."
        ]
        content = "\n".join(lines) + "\n"
        test_file = self.create_test_file(content)
        
        with patch('sys.argv', ['tetris.py', test_file]):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                tetris.main()
                expected_lines = [
                    "....",
                    ".p..",
                    ".#..",
                    "...."
                ]
                expected = "\n".join(expected_lines)
                self.assertEqual(fake_out.getvalue().strip(), expected)
        
        os.unlink(test_file)
    
    def test_invalid_character(self):
        lines = [
            "3 3",
            ".x.",
            "...",
            "..."
        ]
        content = "\n".join(lines) + "\n"
        test_file = self.create_test_file(content)
        
        with patch('sys.argv', ['tetris.py', test_file]):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                tetris.main()
                self.assertEqual(fake_out.getvalue().strip(), "ERROR")
        
        os.unlink(test_file)

if __name__ == '__main__':
    unittest.main()