import math

def ik_2r(x, y, elbow, l1=0.13, l2=0.11):

    r = math.hypot(x, y)

    if r > l1 + l2 or r < abs(l1 - l2):
        return None

    c2 = (r**2 - l1**2 - l2**2)/(2*l1*l2)
    if elbow == "up":
        q2 = math.acos(c2)
    elif elbow == "down":
        q2 = -math.acos(c2)
    else:
        raise ValueError("Invalid elbow configuration")

    phi = math.atan2(y,x)
    beta = math.atan2(l2*math.sin(q2), l1+l2*math.cos(q2))
    q1 = phi - beta
    return q1, q2

q1_up, q2_up = ik_2r(0.12, 0.14, "up")
q1_down, q2_down = ik_2r(0.12, 0.14, "down")

print(f"for the up configuration: q1: {math.degrees(q1_up)} q2:{math.degrees(q2_up)}")
print(f"for the down configuration: q1: {math.degrees(q1_down)} q2:{math.degrees(q2_down)}")

if __name__ == "__main__":
    from scara_fk_practice import fk_scara_2r

    for elbow in ("up", "down"):
        q1, q2 = ik_2r(0.12, 0.14, elbow)

        x, y = fk_scara_2r(q1, q2)

        print(f"{elbow}: x={x:.6f}, y={y:.6f}")
