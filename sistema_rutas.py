# ------------------------------------
# Sistema Inteligente de Rutas (Python puro)
# ------------------------------------

# Base de conocimiento: reglas lógicas de conexiones
# Formato: "si estoy en origen y quiero ir a destino, el costo es tiempo"
conexiones = {
    "A": {"B": 5, "D": 7},
    "B": {"C": 10, "E": 12},
    "C": {"E": 6},
    "D": {"C": 3},
    "E": {}  # nodo terminal, sin salidas
    "F": {"A": 3}
}

# Algoritmo de búsqueda: Dijkstra (mejor ruta en grafos con pesos)
def mejor_ruta(origen, destino):
    no_visitados = set(conexiones.keys())
    distancias = {nodo: float('inf') for nodo in conexiones}
    anteriores = {nodo: None for nodo in conexiones}

    distancias[origen] = 0

    while no_visitados:
        # Escoger el nodo con menor distancia conocida
        actual = min(no_visitados, key=lambda nodo: distancias[nodo])

        if actual == destino:
            break

        no_visitados.remove(actual)

        for vecino, tiempo in conexiones.get(actual, {}).items():
            nueva_dist = distancias[actual] + tiempo
            if nueva_dist < distancias[vecino]:
                distancias[vecino] = nueva_dist
                anteriores[vecino] = actual

    # Reconstruir la ruta
    ruta = []
    nodo = destino
    while nodo is not None:
        ruta.insert(0, nodo)
        nodo = anteriores[nodo]

    return ruta, distancias[destino]


# ------------------------------------
# Ejecución
# ------------------------------------
if __name__ == "__main__":
    origen = "B"
    destino = "E"
    ruta, tiempo = mejor_ruta(origen, destino)
    print(f"La mejor ruta de {origen} a {destino} es: {' -> '.join(ruta)} en {tiempo} minutos")

