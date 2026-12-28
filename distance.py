Xa = float(input("entrer Xa : "))
Ya = float(input("entrer Ya :"))

a = (Xa, Ya)

Xb = float(input("entrer Xb :"))
Yb = float(input("entrer Yb :"))

b = (Xb, Yb)

distance = ((b[0] - a[0])**2 + (b[1] - a[1])**2)**0.5

print(f"la distance entre le point a et b est {distance:.2f}")