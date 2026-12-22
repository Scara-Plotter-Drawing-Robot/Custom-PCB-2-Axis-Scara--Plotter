import math

L1 = 150 #length of first link in milimeters
L2 = 150 #length of second link in milimeters
def inverse_kinematics(x, y, l1=L1, l2=L2):
    """
    Calculate the inverse kinematics for a 2D robotic arm with two links.

    Parameters:
    x (float): The x-coordinate of the target position.
    y (float): The y-coordinate of the target position.

    Returns:
    tuple: A tuple containing the angles (theta1, theta2) in radians.
           Returns None if the target position is unreachable.
    """
    # Calculate the distance from the origin to the target point
    distance = math.sqrt(x**2 + y**2)

    # Check if the target is reachable
    if distance > (l1 + l2) or distance < abs(l1 - l2):
        return None  # Target is unreachable

    # Calculate the angle for the second joint using the law of cosines
    cos_theta2 = (distance**2 - l1**2 - l2**2) / (2 * l1 * l2)
    theta2 = math.acos(cos_theta2)

    # Calculate the angle for the first joint
    k1 = l1 + l2 * cos_theta2
    k2 = l2 * math.sin(theta2)
    theta1 = math.atan2(y, x) - math.atan2(k2, k1)

    return theta1, theta2

def forward_kinematics(theta1, theta2, l1=L1, l2=L2):
    """
    Calculate the forward kinematics for a 2D robotic arm with two links.

    Parameters:
    theta1 (float): The angle of the first joint in radians.
    theta2 (float): The angle of the second joint in radians.
    l1 (float): The length of the first link.
    l2 (float): The length of the second link.

    Returns:
    tuple: A tuple containing the coordinates (x, y) of the end effector.
    """
    # Calculate the position of the end effector
    x = l1 * math.cos(theta1) + l2 * math.cos(theta1 + theta2)
    y = l1 * math.sin(theta1) + l2 * math.sin(theta1 + theta2)

    return x, y

#test cases
print(inverse_kinematics(1, 1))
# Should return angles for a reachable position and must be consistent with
# forward kinematics for the same angles
print(forward_kinematics(*inverse_kinematics(1, 1)))

print(forward_kinematics(2 * math.pi, math.pi/2)) 
#testing specific angle where first link is horizontal
#second link is vertical perpendicular to first link, should return (150, 150)
print(inverse_kinematics(*forward_kinematics(2 * math.pi, math.pi/2)))
#should return angles 0 and 90 in radian form

#Inverse kinematics 100 randomized points test cases
import random
testcases = []
for i in range(100):
    x = random.randint(-300, 300)
    y = random.randint(-300, 300)
    testcases.append((x, y))
for point in testcases:
    print(inverse_kinematics(*point))
