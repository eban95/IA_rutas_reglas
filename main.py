import argparse
from kb import STATIONS, LINES
from rules import explain_path
from search import a_star

def list_stations():
    for s in sorted(STATIONS.keys()):
        print(s)

def list_lines():
    for k,v in LINES.items():
        print(f"{k}: {v['nombre']} ({v['tipo']})")

def main():
    parser = argparse.ArgumentParser(description="Sistema basado en reglas + A* para rutas de transporte.")
    parser.add_argument("--from", dest="src", help="Estación origen", required=False)
    parser.add_argument("--to", dest="dst", help="Estación destino", required=False)
    parser.add_argument("--objective", choices=["time","transfers","cost"], default="time")
    parser.add_argument("--show-path", action="store_true")
    parser.add_argument("--show-explanations", action="store_true")
    parser.add_argument("--list-stations", action="store_true")
    parser.add_argument("--list-lines", action="store_true")
    args = parser.parse_args()

    if args.list_stations:
        list_stations(); return
    if args.list_lines:
        list_lines(); return

    if not args.src or not args.dst:
        print("Debe especificar --from y --to, o usar --list-stations/--list-lines.")
        return

    path, acc = a_star(args.src, args.dst, objective=args.objective)
    if not path:
        print("No se encontró ruta.")
        return

    time, transfers, cost = acc
    print(f"Objetivo: {args.objective}")
    print(f"Origen: {args.src}  ->  Destino: {args.dst}")
    print(f"Tiempo estimado: {time:.1f} min | Transbordos: {transfers} | Costo: {cost} unidades")
    if args.show_path:
        print("Ruta:")
        for i, p in enumerate(path):
            print(f"  {i+1:02d}. {p}")
    if args.show_explanations:
        print("\nExplicación (trazas de reglas):")
        for r in explain_path(path):
            print(" -", r)

if __name__ == "__main__":
    main()
