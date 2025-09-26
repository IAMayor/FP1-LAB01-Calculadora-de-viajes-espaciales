sigue=True
repostar=150000
distancia_km = int(input("¿ Distancia a recorrer (parada cada 15000 km) ?"))  # distancia Tierra - Luna 384400 km
    #velocidad_kmh = int (input("¿ Velocidad ?")) # 5000
    #tiempo_horas = distancia_km / velocidad_kmh
    #tiempo_dias = round (tiempo_horas / 24)
total=0
for parada in range(15000,distancia_km+1,15000):
    print(f"Parada en el km {parada}")
    total+=1
print("Total de paradas para repostar: ", total) 