menu={
    "pasta a la boloñesa":15000,
    "corte de carne":20000,
    "salchipapas":10000,
    "hamburgeza":30000
}
total=0
print("menu del restaurante")
for comida, precio in menu.items():
    print(f"{comida},{precio}")

while True:
    pedido= input("¿que le gustaria pedir el dia de hoy? para terminar diga (gracias es todo): ")
    if pedido == "gracias es todo":
        break
    if pedido in menu:
        total += menu[pedido]
        print(f"{pedido} agregado su total es {total}:")
    else:
        print("esta camida no esta en el menu")

print(f"el total a pagar es:{total}")