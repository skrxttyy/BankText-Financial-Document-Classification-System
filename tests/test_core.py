import unittest
from banktext.core import *

class RoutingTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(route(None, ' ', .5)['reason'], 'empty_text')

    def test_threshold(self):
        model = fit([{'text': 'loan interest', 'label': 'loan'}, {'text': 'payment transfer', 'label': 'payment'}])
        self.assertEqual(route(model, 'loan interest', 1)['decision'], 'review')
        self.assertEqual(route(model, 'loan interest', 0)['label'], 'loan')
