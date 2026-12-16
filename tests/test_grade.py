import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'skills/exampilot/scripts'))
from grade import grade

class ChatQuiz(unittest.TestCase):
    def run_quiz(self,text):
        return grade(['B','AC','对','D','错'],['ABCD','ABCD','判断','ABCD','判断'],text)

    def test_batch(self):
        self.assertEqual(self.run_quiz('b，ＣＡ、正确 D ×')['score'],5)

    def test_missing(self):
        self.assertEqual(self.run_quiz('B AC 对 D'),{'status':'review'})

    def test_invalid(self):
        self.assertEqual(self.run_quiz('B AAC 对 Z 错')['items'],[2,4])

    def test_wrong(self):
        self.assertEqual(self.run_quiz('A C 对 D F')['wrong'],[1,2])

    def test_question(self):
        self.assertEqual(self.run_quiz('第二题为什么选这个？')['status'],'review')
