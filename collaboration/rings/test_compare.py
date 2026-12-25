import csv
import io
import tempfile
import unittest
from pathlib import Path
import compare as c


def mock(dx):
    stream = io.StringIO()
    w = csv.writer(stream)
    w.writerow("card quality shoulder hand mark vertices contact breaks crossings notes".split())
    for n in c.CARDS:
        w.writerow([n,"test","","%s,55"%(64+dx),"",f"{70+dx},57; {127+dx},51","","","","<script>"])
    return stream.getvalue().encode()


class Tests(unittest.TestCase):
    def test_locked(self):
        points = c.original((c.HERE/"points").read_bytes())
        self.assertEqual(sum(bool(x["hand"]) for x in points.values()),45)
        self.assertEqual(sum(bool(x["lines"]) for x in points.values()),28)
        with self.assertRaises(ValueError):
            c.original(b"edited")

    def test_direction(self):
        a = [(0,0),(10,0)]
        result = c.endpoints([a,a[::-1],[(10,4),(0,0)]])
        self.assertEqual((result["end1"],result["end2"]),(0,4))
        self.assertEqual(c.diameter([(0,0),(3,4),(6,8)]),10)

    def test_missing(self):
        forms = [c.read_form(mock(i)) for i in range(3)]
        forms[2][1]["lines"] = None
        self.assertEqual(c.score(1,(0,1,2),forms)["status"],"unknown")
        forms[2][1]["lines"] = []
        self.assertEqual(c.score(1,(0,1,2),forms)["status"],"presence_disagreement")
        forms[2][1]["lines"] = [[(0,0),(5,5)]]*2
        self.assertEqual(c.score(1,(0,1,2),forms)["status"],"multiple_review")
        self.assertNotIn("ends", c.score(1,(0,1,2),forms))
        self.assertEqual(c.score(1,(0,1),forms)["ends"],1)

    def test_input(self):
        for s in ["-3,1","201,0","4,4 oops","4,"]:
            with self.assertRaises(ValueError):
                c.coords(s)
        self.assertEqual(c.coords("[(10,20), (3.5, 5)]"),[(10,20),(3.5,5)])
        for data in [mock(0).replace(b"51,test",b"1,test"),mock(0).split(b"51,test")[0]]:
            with self.assertRaises(ValueError):
                c.read_form(data)

    def test_full(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            a,b,out = root/"a.csv",root/"b.csv",root/"output"
            a.write_bytes(mock(0))
            b.write_bytes(mock(0))
            with self.assertRaises(ValueError):
                c.run(a,b,out)
            b.write_bytes(mock(5))
            c.run(a,b,out)
            rows = list(csv.DictReader((out/"cards.csv").read_text().splitlines()))
            self.assertEqual(len(rows),204)
            self.assertEqual(float(rows[2]["hand"]),5)
            self.assertEqual(float(rows[2]["ends"]),5)
            self.assertEqual(sum(bool(r["ends"]) for r in rows[:51]),28)
            self.assertNotIn("<script>",(out/"report.html").read_text())
            self.assertEqual((out/"report.html").read_text().count("<article>"),51)
            with self.assertRaises(FileExistsError):
                c.run(a,b,out)
