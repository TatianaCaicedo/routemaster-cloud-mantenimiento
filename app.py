# RouteMaster Cloud - Sistema completo HU-01 a HU-05
rutas = []
TARIFA_POR_KM = 3200

def registrar_ruta(id_ruta, origen, destino, placa, distancia_km):
    ruta = {"id": id_ruta, "origen": origen, "destino": destino, "placa": placa, "distancia_km": distancia_km, "estado": "En transito", "costo": distancia_km * TARIFA_POR_KM, "novedades": []}
    rutas.append(ruta)
    return ruta

def reportar_novedad(id_ruta, descripcion):
    for r in rutas:
        if r["id"] == id_ruta:
            r["novedades"].append(descripcion)
            r["estado"] = "Retrasado"

def resumen_operativo():
    total = len(rutas)
    costo_total = sum(r["costo"] for r in rutas)
    print(f"Total rutas: {total} - Costo acumulado: ${costo_total}")

if __name__ == "__main__":
    registrar_ruta(1, "Bogota", "Medellin", "KLM-452", 415)
    registrar_ruta(2, "Cali", "Barranquilla", "TRN-890", 1250)
    reportar_novedad(2, "Cierre temporal en via")
    resumen_operativo()
