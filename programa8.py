#programa8
#paloma_guadalupe_cibrian_ramos
dias = int(input("Ingresa los días trabajados: "))
sueldo_diario = float(input("Ingresa tu sueldo diario: "))
trabajo_extra = input("¿Trabajaste días extras? (Sí/No): ").lower()
if trabajo_extra == 'sí':
    dias_extra = int(input("¿Cuántos días extras trabajaste? "))
    sueldo_extra = dias_extra * sueldo_diario
    sueldo_semanal = (dias * sueldo_diario) + sueldo_extra
    print(f"Tu sueldo semanal es: ${sueldo_semanal:.2f}")
else:
    sueldo_semanal = dias * sueldo_diario
    print(f"Tu sueldo semanal es: ${sueldo_semanal:.2f}")+