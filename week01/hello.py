TARGET = 10.0
GRAVITY = 9.8
KP = 8.0
KD = 3.0
DT = 0.05

height = 0.0
speed = 0.0
history = []

for step in range(int(12 / DT)):
    error = TARGET - height
    thrust = GRAVITY + KP * error - KD * speed
    accel = thrust - GRAVITY
    speed += accel * DT
    height += speed * DT
    if height < 0:
        height, speed = 0.0, 0.0
    history.append((step * DT, height))

print("时间(s)  高度(m)")
for t, h in history[::20]:
    print(f"{t:5.1f}   {h:6.2f}")

print()
print("高度曲线（每格约 0.35 米）")
for t, h in history[::40]:
    print(f"{t:5.1f}s |" + "=" * int(h * 3))

print()
print(f"最终高度：{history[-1][1]:.2f} 米（目标 {TARGET} 米）")
