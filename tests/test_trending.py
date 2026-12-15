import unittest
from trending import get_trending_items

class TestTrendingSection(unittest.TestCase):
    def test_valid_sort(self):
        items=[{'id':1,'popularity':50},{'id':2,'popularity':99},{'id':3,'popularity':75}]
        self.assertEqual(get_trending_items(items)[0]['id'],2)
    def test_error(self):
        with self.assertRaises(ValueError):
            get_trending_items(None)
    def test_one_item(self):
        self.assertEqual(len(get_trending_items([{'id':1,'popularity':10}])),1)
    def test_limit(self):
        items=[{'id':i,'popularity':i} for i in range(1,21)]
        self.assertEqual(len(get_trending_items(items,limit=10)),10)
    def test_parameterized(self):
        items=[{'id':i,'popularity':i} for i in range(1,21)]
        for l,exp in [(5,5),(10,10),(15,15)]:
            with self.subTest(limit=l):
                self.assertEqual(len(get_trending_items(items,limit=l)),exp)

    def test_negative_limit_error(self):
        items = [{'id': 1, 'popularity': 10}]
        with self.assertRaises(ValueError):
            get_trending_items(items, limit=-1)
