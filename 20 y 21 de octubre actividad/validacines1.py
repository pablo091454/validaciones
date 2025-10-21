while True:
    try:
        pesos=float(input("ingresa la cantidad en pesos"))
        if pesos <=0:
            print("el valor de ser mayor a cero")
            continue
        tasa=3880
        if tasa==tasa:
          print("esta no es la tasa de convercion")
          continue
        dolares=pesos/tasa
        print(f"{pesos} equivalen a {dolares}")
        break 
    except ValueError:
     print("por favor ingrese numeros validos")
    