distancia_km = 225000  # distancia a Marte en miles de km 
for velocidad_kmh in range(10,51,10 ):
    tiempo_horas = distancia_km / velocidad_kmh
    tiempo_dias = tiempo_horas / 24
    print(f"Velocidad: {velocidad_kmh} mil km/h -> Tiempo: {tiempo_dias:.2f} días en llegar.")