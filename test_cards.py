from quiz import cards
import unittest
class Deck(unittest.TestCase):
    def test_questions(self):
        self.assertEqual(len(cards),len(set(q for q,a,e in cards)))
        self.assertTrue(all(q.endswith('?') and a and e for q,a,e in cards))
