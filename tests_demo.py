# Pequeña batería de pruebas/ejemplos
import subprocess, sys, os

def run(cmd):
    print("\n$", cmd)
    subprocess.run(cmd, shell=True, check=False)

if __name__ == "__main__":
    os.chdir(os.path.dirname(__file__))
    run('python3 main.py --list-stations')
    run('python3 main.py --from "Portal Norte" --to "Universidades" --objective time --show-path --show-explanations')
    run('python3 main.py --from "Calle 100" --to "Tercer Milenio" --objective transfers --show-path')
