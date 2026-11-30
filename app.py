# RouteMaster Cloud - Modulo base de gestion de rutas
rutas = []

def listar_rutas():
    if not rutas:
        print("No hay rutas registradas actualmente.")
        return
    for r in rutas:
        print(r)

if __name__ == "__main__":
    print("=== Bienvenido a RouteMaster Cloud ===")
    listar_rutas()
