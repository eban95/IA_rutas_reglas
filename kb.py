# Hechos (BK): estaciones, líneas y conexiones locales (Bogotá simplificada)
# Nota: Las coordenadas son aproximadas y solo para fines académicos.

from math import radians, sin, cos, asin, sqrt

# -------- Estaciones (nombre -> (lat, lon)) --------
STATIONS = {
    "Portal Norte": (4.7606, -74.0460),
    "Calle 161":    (4.7429, -74.0452),
    "Toberín":      (4.7309, -74.0455),
    "Calle 146":    (4.7194, -74.0463),
    "Calle 142":    (4.7148, -74.0467),
    "Calle 100":    (4.6795, -74.0534),
    "Virrey":       (4.6726, -74.0565),
    "Calle 76":     (4.6569, -74.0590),
    "Héroes":       (4.6712, -74.0583),
    "Calle 72":     (4.6532, -74.0610),
    "Calle 57":     (4.6451, -74.0668),
    "Calle 45":     (4.6400, -74.0714),
    "Avenida 39":   (4.6364, -74.0747),
    "Calle 26":     (4.6341, -74.0819),
    "Calle 22":     (4.6321, -74.0851),
    "Calle 19":     (4.6320, -74.0905),
    "Av. Jiménez":  (4.6055, -74.0754),
    "Tercer Milenio": (4.6015, -74.0780),
    "San Victorino": (4.6068, -74.0787),
    "Universidades": (4.6076, -74.0701),
}

# -------- Líneas (tipo) --------
# line_id -> dict(nombre, tipo)
LINES = {
    "BRT_NQS": {"nombre": "Troncal Autonorte", "tipo": "BRT"},
    "BRT_CARACAS": {"nombre": "Troncal Caracas", "tipo": "BRT"},
    "BRT_EJE_AMBIENTAL": {"nombre": "Eje Ambiental", "tipo": "BRT"},
    "ALIM_NORTE": {"nombre": "Alimentador Norte", "tipo": "Alimentador"},
}

# -------- Relación serves(line, station) --------
SERVES = {
    "BRT_NQS": [
        "Portal Norte", "Calle 161", "Toberín", "Calle 146", "Calle 142",
        "Calle 100", "Virrey", "Calle 76", "Calle 72", "Calle 57", "Calle 45",
        "Avenida 39", "Calle 26", "Calle 22", "Calle 19"
    ],
    "BRT_CARACAS": [
        "Calle 76", "Calle 72", "Calle 57", "Calle 45",
        "Avenida 39", "Calle 26", "Calle 22", "Calle 19", "Av. Jiménez",
        "San Victorino", "Tercer Milenio", "Universidades"
    ],
    "BRT_EJE_AMBIENTAL": [
        "Av. Jiménez", "Universidades"
    ],
    "ALIM_NORTE": [
        "Portal Norte", "Calle 161"
    ]
}

# -------- Conexiones básicas (connected/6) --------
# connected(StationA, StationB, line_id, mode, time_minutes, cost_units)
# Se consideran bidireccionales. Tiempos aproximados.
CONNECTED = []

def add_segment(a, b, line, mode, t, c):
    CONNECTED.append((a, b, line, mode, t, c))
    CONNECTED.append((b, a, line, mode, t, c))

def seed_connections():
    # Tramos consecutivos por línea principal
    for line in ("BRT_NQS",):
        seq = SERVES[line]
        for i in range(len(seq)-1):
            add_segment(seq[i], seq[i+1], line, "BRT", 3, 200)  # ~3 min, costo 200 unidad

    for line in ("BRT_CARACAS",):
        seq = SERVES[line]
        for i in range(len(seq)-1):
            add_segment(seq[i], seq[i+1], line, "BRT", 2, 200)

    # Eje Ambiental corto
    add_segment("Av. Jiménez", "Universidades", "BRT_EJE_AMBIENTAL", "BRT", 2, 0)

    # Alimentador Norte
    add_segment("Portal Norte", "Calle 161", "ALIM_NORTE", "Alimentador", 5, 0)

seed_connections()

# -------- Utilidades --------
def haversine_km(a, b):
    lat1, lon1 = STATIONS[a]
    lat2, lon2 = STATIONS[b]
    r = 6371.0
    dlat = radians(lat2-lat1)
    dlon = radians(lon2-lon1)
    la1, la2 = radians(lat1), radians(lat2)
    x = sin(dlat/2)**2 + cos(la1)*cos(la2)*sin(dlon/2)**2
    return 2 * r * asin(sqrt(x))
