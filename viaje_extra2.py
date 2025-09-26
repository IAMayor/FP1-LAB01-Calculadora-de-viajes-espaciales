distancia_km = int(input("¿ Distancia a recorrer ?"))  # distancia Tierra - Luna 384400 km
velocidad_kmh = int (input("¿ Velocidad ?")) # 5000
tiempo_horas = distancia_km / velocidad_kmh
tiempo_dias = round (tiempo_horas / 24)
if tiempo_dias >=7 :
    semanas=tiempo_dias//7
dias= tiempo_dias%7
print(f"{semanas} semanas y {dias} días en llegar.")