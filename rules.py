# Reglas lógicas implementadas como predicados en Python (estilo Horn)
from collections import defaultdict
from kb import STATIONS, LINES, SERVES, CONNECTED

# Hechos básicos expuestos como predicados
def station(s): 
    return s in STATIONS

def line(l): 
    return l in LINES

def serves(line_id, station_name):
    return station(station_name) and line_id in SERVES and station_name in SERVES[line_id]

def connected(a, b, line_id=None):
    """Predicate connected/3: existe conexión directa a->b (opcionalmente por línea)."""
    for (x,y,l,mode,t,c) in CONNECTED:
        if x==a and y==b and (line_id is None or l==line_id):
            return True
    return False

# Derivados / reglas
def same_line(a, b):
    """Regla: two stations are on the same line if there exists a line that serves both."""
    for l, sts in SERVES.items():
        if a in sts and b in sts:
            return True
    return False

def transfer(station_name):
    """Regla: hay posibilidad de transbordo si >=2 líneas sirven la estación."""
    count = sum(1 for l, sts in SERVES.items() if station_name in sts)
    return count >= 2

def lines_at(station_name):
    return [l for l, sts in SERVES.items() if station_name in sts]

def neighbors(a):
    """Regla: neighbors/1: devuelve vecinos accesibles desde a (estación, línea, tiempo, costo)."""
    res = []
    for (x,y,l,mode,t,c) in CONNECTED:
        if x == a:
            res.append((y,l,t,c))
    return res

def explain_path(path):
    """Devuelve una explicación basada en reglas para una ruta completa."""
    if not path: return []
    rules = []
    for i in range(len(path)-1):
        a, b = path[i], path[i+1]
        # regla connected
        used_lines = [l for (x,y,l,_,_,_) in CONNECTED if x==a and y==b]
        if used_lines:
            rules.append(f"connected({a}, {b}) por línea {used_lines[0]}")
        # regla same_line (si aplica en tramos consecutivos)
        if i>0:
            prev = path[i-1]
            if same_line(prev, b):
                rules.append(f"same_line({prev}, {b}) -> evita transbordo")
        # regla transfer (si se cambia de línea en 'a')
        a_lines = lines_at(a)
        b_lines = lines_at(b)
        if set(a_lines) and set(b_lines) and set(a_lines).isdisjoint(set(b_lines)) and transfer(a):
            rules.append(f"transfer({a}) -> cambio de línea permitido")
    return rules
