#programa7
#paloma_guadalupe_cibrian_ramos
cantidad = float(input("Ingresa la cantidad de productos: "))
precio = float(input("Ingresa el precio del producto: "))
total = cantidad * precio
if total > 500:
    total = total * 0.8  # Aplica 20% de descuento
else:
    total = total * 0.9  # Aplica 10% de descuento
print(f"El total a pagar es: ${total:.2f}")