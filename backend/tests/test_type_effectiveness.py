import unittest
from type_effectiveness import calculateEffectiveness, getWeaknesses, getResistances, getImmunities


class TestTypeEffectiveness(unittest.TestCase):

    def testSingleTypeWeakness(self):
        self.assertEqual(calculateEffectiveness("Fire", ["Grass"]), 2)

    def testSingleTypeResistance(self):
        self.assertEqual(calculateEffectiveness("Fire", ["Water"]), 0.5)

    def testNeutralEffectiveness(self):
        self.assertEqual(calculateEffectiveness("Normal", ["Normal"]), 1)

    def testDoubleWeakness(self):
        self.assertEqual(calculateEffectiveness("Fire", ["Grass", "Steel"]), 4)

    def testDoubleResistance(self):
        self.assertEqual(calculateEffectiveness("Normal", ["Steel", "Rock"]), 0.25)

    def testCancellingEffectiveness(self):
        self.assertEqual(calculateEffectiveness("Fighting", ["Steel", "Psychic"]), 1)

    def testImmunity(self):
        self.assertEqual(calculateEffectiveness("Electric", ["Water", "Ground"]), 0)