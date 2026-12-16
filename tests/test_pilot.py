import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'skills/exampilot/scripts'))
import pilot


class LessonTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.out = Path(folder.name)/'lesson.html'
        self.d = pilot.read(pilot.ROOT/'demo.json')
        self.rows = [dict(id=f'1.{n}',file='demo',num=n,text=f'example{n}') for n in (1,2,3)]

    def build(self):
        pilot.build(self.rows,self.d,self.out)

    def test_demo(self):
        pilot.demo(self.out)
        self.assertNotIn('__DATA__',self.out.read_text(encoding='utf8'))

    def test_no_excluded_image_or_text(self):
        self.build()
        self.assertNotIn('example3',self.out.read_text(encoding='utf8'))

    def test_range(self):
        self.d['quiz'][0]['page']='1.3'
        self.assertRaises(ValueError,self.build)

    def test_keyword(self):
        self.d['quiz'][1]['why']='岭回归'
        self.assertRaises(ValueError,self.build)

    def test_type(self):
        self.d['types']=['判断']
        self.assertRaises(ValueError,self.build)

    def test_answer(self):
        self.d['quiz'][0]['answer']=[5]
        self.assertRaises(ValueError,self.build)

    def test_escape(self):
        self.d['lesson']='</script><script>alert(1)</script>'
        self.build()
        self.assertEqual(self.out.read_text(encoding='utf8').count('</script>'),1)
