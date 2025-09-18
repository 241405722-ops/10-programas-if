#programa10
#paloma_guadalupe_cibrian_ramos
mes = input("Ingresa el nombre de un mes (Ej: Enero, Febrero, etc.): ").capitalize()
meses = {
    "Enero": 1,
    "Febrero": 2,
    "Marzo": 3,
    "Abril": 4,
    "Mayo": 5,
    "Junio": 6,
    "Julio": 7,
    "Agosto": 8,
    "Septiembre": 9,
    "Octubre": 10,
    "Noviembre": 11,
    "Diciembre": 12
}
if mes in meses:
    print(f"El número del mes {mes} es: {meses[mes]}")
else:
    print("Mes no válido.")