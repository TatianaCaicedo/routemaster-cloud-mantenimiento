# RouteMaster Cloud - Implementacion HU-01 y HU-02
rutas = []

def registrar_ruta(id_ruta, origen, destino, placa, distancia_km):
    ruta = {"id": id_ruta, "origen": origen, "destino": destino, "placa": placa, "distancia_km": distancia_km, "estado": "En transito", "costo": 0, "novedades": []}
    rutas.append(ruta)
    return ruta

def consultar_por_estado(estado):
    return [r for r in rutas if r["estado"].lower() == estado.lower()]

if __name__ == "__main__":
    registrar_ruta(1, "Bogota", "Medellin", "KLM-452", 415)
    registrar_ruta(2, "Cali", "Barranquilla", "TRN-890", 1250)
    print(consultar_por_estado("En transito"))
