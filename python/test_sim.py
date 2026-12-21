import unittest
import ik 

class TestKinematics(unittest.TestCase):
    def test_known_example(self):
        """(0,200) mm should give q1=41.8 deg, q2= 96.4 deg (from our proposal)."""
        q1, q2 = ik.inverse_kinematics(0, 200)
        self.assertAlmostEqual(q1, 41.8, delta=0.05)
        self.assertAlmostEqual(q2, 96.4, delta=0.05)

if __name__ == '__main__':
    unittest.main(verbosity=2)

#the answer is a decimal like 41.8103, so the test checks it's whitin 0.05 deg instead of exactly equal. Exact equality is not expected due to rounding errors and the fact that the angles are measured in degrees, which can introduce small inaccuracies. almost never works with decimals. IF we change it from 41.8 to 45.0, run it again, it will fail because the expected value is now outside the acceptable range of the actual value.