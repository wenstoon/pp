v1 = float(input("Скорость в км/ч: "))
v2 = float(input("Скорость в м/с: ")) 

if abs(v1 - v2) < 1e-9:
    print("Скорости равны")
elif v1 > v2:
    print("Больше первая скорость")
else:
    print("Больше вторая скорость")