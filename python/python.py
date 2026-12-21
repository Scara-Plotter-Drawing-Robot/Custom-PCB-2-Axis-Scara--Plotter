#Code written by Valentino Rivera, and Kaleab Geda with assistance from Claude to debug and improve the code.
"""
invkin.py - Forward and inverse kinematics for the 2-joint SCARA drawing robot.

Coordinates are in mm, with the shoulder at (0, 0) and +y pointing out
in front of the robot. Angles are in degrees:
  q1 = shoulder angle, measured from the +x axis (counterclockwise is positive)
  q2 = elbow angle, measured relative to link 1

Run this file directly to self-test it:  python invkin.py
"""
import math
import random

# ---- Robot settings (change these if the build changes) ----
L1 = 150.0              # shoulder-to-elbow length, mm
L2 = 150.0              # elbow-to-pen length, mm
ELBOW = +1              # +1 or -1: which of the two IK solutions to use. Keep it fixed!

# Drawing area: 150 mm wide x 200 mm long, in front of the shoulder
AREA_X = (-75.0, 75.0)
AREA_Y = (60.0, 260.0)


def fk(q1_deg, q2_deg):
    """Forward kinematics: joint angles (deg) -> pen position (x, y) in mm."""
    q1 = math.radians(q1_deg)
    q12 = q1 + math.radians(q2_deg)
    x = L1 * math.cos(q1) + L2 * math.cos(q12)
    y = L1 * math.sin(q1) + L2 * math.sin(q12)
    return x, y


def elbow_position(q1_deg):
    """Where the elbow joint is (useful for drawing the arm)."""
    q1 = math.radians(q1_deg)
    return L1 * math.cos(q1), L1 * math.sin(q1)


def ik(x, y):
    """Inverse kinematics: pen position (x, y) in mm -> joint angles (q1, q2) in deg.

    Raises ValueError if the point is out of reach.
    """
    r2 = x * x + y * y
    c2 = (r2 - L1 * L1 - L2 * L2) / (2 * L1 * L2)   # law of cosines
    if c2 < -1.0 or c2 > 1.0:
        raise ValueError(f"Point ({x:.1f}, {y:.1f}) is out of reach "
                         f"(distance {math.sqrt(r2):.1f} mm, max {L1 + L2:.0f} mm)")
    q2 = ELBOW * math.acos(c2)
    q1 = math.atan2(y, x) - math.atan2(L2 * math.sin(q2), L1 + L2 * math.cos(q2))
    return math.degrees(q1), math.degrees(q2)


def in_drawing_area(x, y):
    return AREA_X[0] <= x <= AREA_X[1] and AREA_Y[0] <= y <= AREA_Y[1]


def _self_test(n=100):
    """Check IK against FK for random points in the drawing area (plan test: within 0.1 mm)."""
    worst = 0.0
    for _ in range(n):
        x = random.uniform(*AREA_X)
        y = random.uniform(*AREA_Y)
        q1, q2 = ik(x, y)
        xb, yb = fk(q1, q2)
        worst = max(worst, math.hypot(xb - x, yb - y))
    print(f"Checked {n} random points: worst error = {worst:.2e} mm",
          "PASS" if worst < 0.1 else "FAIL")

    # The worked example from our proposal: (0, 200) -> q1 = 41.8, q2 = 96.4
    q1, q2 = ik(0, 200)
    print(f"ik(0, 200) = q1 {q1:.1f} deg, q2 {q2:.1f} deg  (expected 41.8, 96.4)")

    # Corners of the drawing area must all be reachable
    for cx in AREA_X:
        for cy in AREA_Y:
            ik(cx, cy)
    print("All 4 drawing-area corners are reachable")


if __name__ == "__main__":
    _self_test()

