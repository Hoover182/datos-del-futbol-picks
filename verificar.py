"""Comprueba la cadena de hashes de picks.csv y resultados.csv.

hash = sha256 de la lista JSON [hash_anterior, campo 1, campo 2, ...], con los
campos en el orden del archivo. La primera fila usa GENESIS como hash anterior.
"""
import csv
import hashlib
import json
import sys

GENESIS = "0" * 64


def hash_fila(fila, columnas):
    datos = [fila[c] for c in columnas if c not in ("hash", "hash_anterior")]
    texto = json.dumps([fila["hash_anterior"]] + datos, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()


def verificar(ruta):
    with open(ruta, encoding="utf-8", newline="") as f:
        lector = csv.DictReader(f)
        filas, columnas = list(lector), lector.fieldnames
    anterior = GENESIS
    for i, fila in enumerate(filas, 1):
        if fila["n"] != str(i):
            raise ValueError(f"{ruta}: fila {i} tiene n={fila['n']}")
        if fila["hash_anterior"] != anterior or fila["hash"] != hash_fila(fila, columnas):
            raise ValueError(f"{ruta}: la fila {i} no coincide con la cadena")
        anterior = fila["hash"]
    return len(filas), anterior


if __name__ == "__main__":
    try:
        for r in ("picks.csv", "resultados.csv"):
            print(r, *verificar(r))
    except ValueError as e:
        sys.exit(f"ERROR: {e}")
