# Implementación de búsqueda A* con funciones objetivo configurables
from heapq import heappush, heappop
from kb import haversine_km, STATIONS
from rules import neighbors, lines_at

def heuristic(a, b):
    # Distancia geodésica -> min aprox en BRT (20 km/h ~ 0.333 km/min)
    km = haversine_km(a, b)
    return km / 0.333

def aggregate_cost(acc_cost, step_cost, objective, prev_station, curr_station, next_station):
    time, transfers, cost = acc_cost
    step_time, step_money = step_cost

    # Penalización por transbordo (si la línea cambia entre estaciones consecutivas)
    transfer_penalty = 0
    if prev_station is not None:
        prev_lines = set(lines_at(prev_station)) & set(lines_at(curr_station))
        curr_lines = set(lines_at(curr_station)) & set(lines_at(next_station))
        if prev_lines and curr_lines and prev_lines.isdisjoint(curr_lines):
            transfer_penalty = 5  # minutos
            transfers += 1

    time += step_time + transfer_penalty
    cost += step_money

    if objective == "time":
        return (time, transfers, cost), time
    elif objective == "transfers":
        # pondera transbordos más fuerte
        score = transfers*10 + time*0.1 + cost*0.01
        return (time, transfers, cost), score
    elif objective == "cost":
        score = cost + time*0.05
        return (time, transfers, cost), score
    else:
        # default time
        return (time, transfers, cost), time

def a_star(start, goal, objective="time", max_expansions=20000):
    if start not in STATIONS or goal not in STATIONS:
        raise ValueError("Estación no reconocida.")
    frontier = []
    heappush(frontier, (0, start, None, 0, (0,0,0)))  # (f, current, prev, g_time, acc_cost)
    came_from = {start: None}
    g_score = {start: 0}
    acc_costs = {start: (0,0,0)}  # (time, transfers, money)

    expansions = 0
    while frontier and expansions < max_expansions:
        f, current, prev, g_time, acc_cost = heappop(frontier)
        expansions += 1
        if current == goal:
            # reconstruye ruta
            path = []
            node = current
            while node is not None:
                path.append(node)
                node = came_from[node]
            path.reverse()
            return path, acc_cost

        for (neighbor, line_id, t, c) in neighbors(current):
            new_acc_cost, score_component = aggregate_cost(acc_cost, (t,c), objective, prev, current, neighbor)
            tentative_g = g_time + t
            h = heuristic(neighbor, goal)
            f_new = score_component + h*0.7  # ligeramente informada

            if neighbor not in g_score or tentative_g < g_score[neighbor]:
                g_score[neighbor] = tentative_g
                came_from[neighbor] = current
                acc_costs[neighbor] = new_acc_cost
                heappush(frontier, (f_new, neighbor, current, tentative_g, new_acc_cost))

    return None, None
