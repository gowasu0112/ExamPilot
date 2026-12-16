import csv
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'skills/exampilot/scripts'))
from grade import grade


class BatchRegression(unittest.TestCase):
    def test_original_36_synthetic_inputs(self):
        with Path(__file__).with_name('batch36.csv').open(encoding='utf8') as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 36)
        for row in rows:
            with self.subTest(reply=row['input']):
                result = grade(['B','AC','对','D','错'],
                               ['ABCD','ABCD','判断','ABCD','判断'],row['input'])
                if row['expected']=='确认':
                    self.assertEqual(result.get('status'),'review')
                else:
                    self.assertEqual(result['score'],int(row['expected']))

    def test_numbering(self):
        for reply in ('１、Ｂ ２、ＣＡ ３、对','1. B 2. AC 3. T','1:B,2:AC,3:对'):
            self.assertEqual(grade(['B','AC','对'],['ABCD','ABCD','判断'],reply)['score'],3)
        self.assertEqual(grade(['A']*10,['AB']*10,' '.join(f'{i}.A' for i in range(1,11)))['score'],10)

    def test_ambiguous_numbering(self):
        for reply in ('1.B 1.A','2.B 1.A','1.B 3.A','B 2.A','1.B A','1.B 2.A？'):
            self.assertEqual(grade(['B','A'],['AB','AB'],reply)['status'],'review')

    def test_explicit_types(self):
        self.assertEqual(grade(['A','B'],['AB','AB'],'AB AB',['多选','单选'])['items'],[2])
        self.assertEqual(grade(['A'],['AB'],'AB',['多选'])['score'],0)
