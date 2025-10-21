
meta = float(input("ingresa tu meta de ahorro: "))
cuota = float(input("ingresa cuánto ahorrarás cada mes: "))

ahorrado = 0
meses = 0

while ahorrado < meta:
    ahorrado += cuota
    meses += 1
    print(f"mes {meses}: ahorraste {cuota} tu Total ahorrado: {ahorrado}")

print(f"felicidades lograste ahorrar {ahorrado} en {meses} meses.")
