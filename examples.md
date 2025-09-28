# Ejemplos de uso

Rutas típicas en la BK de ejemplo (Bogotá, simplificada):

```bash
python3 main.py --from "Portal Norte" --to "Universidades" --objective time --show-path --show-explanations
python3 main.py --from "Calle 100"     --to "Tercer Milenio" --objective transfers --show-path
python3 main.py --from "Virrey"        --to "Héroes" --objective cost --show-path
```

Listar estaciones/líneas disponibles:

```bash
python3 main.py --list-stations
python3 main.py --list-lines
```
