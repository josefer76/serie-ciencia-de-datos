"""Genera los datos de práctica de la tienda de Doña Marta para el Tomo 2.

Tomo 2 (Herramientas Python para Data Science). Los datos NO pertenecen a
ninguna empresa ni persona: los crea este programa con una semilla fija, de
modo que cualquiera que lo ejecute obtiene exactamente los mismos archivos.

Archivos que escribe (separados por punto y coma, como los exporta un
programa configurado en español; texto en UTF-8):

  pedidos_tienda_2.csv   un año de pedidos (noviembre de 2025 a octubre de
                         2026), con los problemas típicos de los datos reales
  clientes_tienda_2.csv  los clientes de la tienda
  productos_tienda_2.csv el catálogo, con el costo de cada producto

Problemas que se introducen a propósito en los pedidos, para practicar:
  - pedidos exportados dos veces (filas repetidas idénticas),
  - ciudades escritas de varias formas,
  - cantidades sin dato ("N/D"), en cero o imposibles (250),
  - precios sin dato ("N/D") o negativos,
  - costo de envío sin dato en algunos pedidos por internet.
Problemas en los clientes: un código repetido y un cliente que compra pero no
aparece en la tabla de clientes.
"""
import csv
from datetime import date, timedelta

import numpy as np

SEMILLA = 20261130
INICIO = date(2025, 11, 1)
FIN = date(2026, 10, 31)
NUMERO_CLIENTES = 400
PEDIDOS_POR_DIA_BASE = 30

# producto: (categoria, precio en pesos, costo en pesos)
PRODUCTOS = {
    "camisa": ("ropa", 45000, 24000),
    "jean": ("ropa", 120000, 66000),
    "chaqueta": ("ropa", 230000, 128000),
    "medias": ("ropa", 15000, 6000),
    "gorra": ("ropa", 35000, 17000),
    "sarten": ("hogar", 89000, 52000),
    "olla": ("hogar", 75000, 43000),
    "toalla": ("hogar", 32000, 15000),
    "cojin": ("hogar", 28000, 12000),
    "audifonos": ("electronica", 150000, 98000),
    "cargador": ("electronica", 45000, 21000),
    "parlante": ("electronica", 210000, 140000),
}
# Popularidad relativa de cada producto (mismo orden que PRODUCTOS).
PESOS_PRODUCTO = [14, 9, 4, 16, 8, 5, 5, 9, 7, 6, 10, 3]
PROBABILIDAD_DEVOLUCION = {"ropa": 0.12, "hogar": 0.04, "electronica": 0.07}
CIUDADES = ["bogota", "medellin", "cali", "cartagena", "barranquilla"]
PESOS_CIUDAD = [38, 24, 16, 12, 10]
FORMAS_DE_ESCRIBIR = {
    "bogota": ["Bogotá", "Bogotá", "Bogotá", "BOGOTA", "bogota "],
    "medellin": ["Medellín", "Medellín", "Medellín", "MEDELLIN"],
    "cali": ["Cali", "Cali", "Cali", " CALI"],
    "cartagena": ["Cartagena", "Cartagena", "CARTAGENA "],
    "barranquilla": ["Barranquilla", "Barranquilla", "barranquilla"],
}
CIUDAD_BIEN_ESCRITA = {"bogota": "Bogotá", "medellin": "Medellín",
                       "cali": "Cali", "cartagena": "Cartagena",
                       "barranquilla": "Barranquilla"}
# Los 12 clientes del Tomo 1 son los primeros códigos.
NOMBRES_TOMO_1 = ["Ana", "Luis", "Marta", "Pedro", "Sofía", "Carlos",
                  "Diana", "Jorge", "Lucía", "Andrés", "Paula", "Felipe"]
NOMBRES = ["Ana", "Luis", "Marta", "Pedro", "Sofía", "Carlos", "Diana",
           "Jorge", "Lucía", "Andrés", "Paula", "Felipe", "Camila", "Juan",
           "Valentina", "Santiago", "Daniela", "Mateo", "Laura", "Sebastián",
           "Mariana", "Nicolás", "Gabriela", "Alejandro", "Natalia",
           "Ricardo", "Isabel", "Tomás", "Carolina", "Esteban"]
APELLIDOS = ["Gómez", "Rodríguez", "López", "Martínez", "García", "Pérez",
             "Sánchez", "Ramírez", "Torres", "Díaz", "Vargas", "Rojas",
             "Moreno", "Castro", "Ortiz", "Jiménez", "Herrera", "Medina"]


def factor_dia(dia):
    """Más pedidos los sábados, en diciembre y a medida que la tienda crece."""
    semana = [0.85, 0.9, 0.9, 0.95, 1.15, 1.6, 0.65][dia.weekday()]
    mes = {12: 1.7, 1: 0.8, 5: 1.1, 6: 1.1}.get(dia.month, 1.0)
    crecimiento = 1 + 0.6 * (dia - INICIO).days / (FIN - INICIO).days
    return semana * mes * crecimiento


def generar(rng):
    """Devuelve (pedidos, clientes, productos) como listas de diccionarios."""
    nombres_productos = list(PRODUCTOS)
    p_producto = np.array(PESOS_PRODUCTO) / sum(PESOS_PRODUCTO)
    p_ciudad = np.array(PESOS_CIUDAD) / sum(PESOS_CIUDAD)

    clientes = []
    for numero in range(1, NUMERO_CLIENTES + 1):
        if numero <= len(NOMBRES_TOMO_1):
            nombre = NOMBRES_TOMO_1[numero - 1]
        else:
            nombre = str(rng.choice(NOMBRES))
        ciudad = str(rng.choice(CIUDADES, p=p_ciudad))
        registro = INICIO - timedelta(days=int(rng.integers(0, 900)))
        clientes.append({
            "codigo_cliente": f"{numero:05d}",
            "nombre": f"{nombre} {rng.choice(APELLIDOS)}",
            "ciudad_registro": CIUDAD_BIEN_ESCRITA[ciudad],
            "fecha_registro": registro.strftime("%d/%m/%Y"),
            "segmento": str(rng.choice(["nuevo", "frecuente", "vip"],
                                       p=[0.5, 0.4, 0.1])),
            "_ciudad": ciudad,
        })
    # Los clientes vip y frecuentes compran más a menudo.
    peso_cliente = np.array([{"nuevo": 1, "frecuente": 3, "vip": 6}
                             [c["segmento"]] for c in clientes], dtype=float)
    peso_cliente /= peso_cliente.sum()

    pedidos = []
    dia = INICIO
    while dia <= FIN:
        cantidad_pedidos = rng.poisson(PEDIDOS_POR_DIA_BASE * factor_dia(dia))
        for _ in range(cantidad_pedidos):
            cliente = clientes[rng.choice(NUMERO_CLIENTES, p=peso_cliente)]
            producto = str(rng.choice(nombres_productos, p=p_producto))
            categoria, precio, _costo = PRODUCTOS[producto]
            canal = "web" if rng.random() < 0.35 + 0.25 * (
                (dia - INICIO).days / (FIN - INICIO).days) else "tienda"
            ciudad = (cliente["_ciudad"] if rng.random() < 0.9
                      else str(rng.choice(CIUDADES, p=p_ciudad)))
            envio = (str(int(rng.choice([8000, 12000, 15000])))
                     if canal == "web" else "0")
            pedidos.append({
                "fecha": dia.strftime("%d/%m/%Y"),
                "codigo_cliente": cliente["codigo_cliente"],
                "ciudad": str(rng.choice(FORMAS_DE_ESCRIBIR[ciudad])),
                "canal": canal,
                "categoria": categoria,
                "producto": producto,
                "precio_unitario": str(precio),
                "cantidad": str(int(rng.choice([1, 1, 1, 2, 2, 3, 4]))),
                "descuento": str(rng.choice(["0,00", "0,00", "0,00",
                                             "0,05", "0,10", "0,15"])),
                "costo_envio": envio,
                "devuelto": "si" if rng.random()
                < PROBABILIDAD_DEVOLUCION[categoria] else "no",
            })
        dia += timedelta(days=1)

    n = len(pedidos)
    for i, pedido in enumerate(pedidos, start=1):
        pedido_ordenado = {"codigo_pedido": f"P{i:05d}"}
        pedido_ordenado.update(pedido)
        pedidos[i - 1] = pedido_ordenado

    # Errores de digitación y de exportación, en posiciones al azar.
    def posiciones(cuantas):
        return rng.choice(n, size=cuantas, replace=False)

    for i in posiciones(45):
        pedidos[i]["cantidad"] = "N/D"
    for i in posiciones(8):
        pedidos[i]["cantidad"] = "0"
    for i in posiciones(5):
        pedidos[i]["cantidad"] = "250"
    for i in posiciones(30):
        pedidos[i]["precio_unitario"] = "N/D"
    for i in posiciones(6):
        pedidos[i]["precio_unitario"] = "-" + pedidos[i]["precio_unitario"]
    web = [i for i, p in enumerate(pedidos) if p["canal"] == "web"]
    for i in rng.choice(web, size=60, replace=False):
        pedidos[i]["costo_envio"] = "N/D"
    # Un cliente que compra pero no está en la tabla de clientes.
    for i in posiciones(3):
        pedidos[i]["codigo_cliente"] = "00999"

    repetidos = [dict(pedidos[i]) for i in posiciones(80)]
    pedidos.extend(repetidos)
    pedidos.sort(key=lambda p: (p["fecha"][6:] + p["fecha"][3:5]
                                + p["fecha"][:2], p["codigo_pedido"]))

    # Un código de cliente repetido en la tabla de clientes.
    copia = dict(clientes[57])
    copia["segmento"] = "frecuente" if copia["segmento"] != "frecuente" \
        else "vip"
    clientes.insert(58, copia)
    for c in clientes:
        del c["_ciudad"]

    productos = [{"producto": p, "categoria": c, "precio_lista": str(pr),
                  "costo_unitario": str(co)}
                 for p, (c, pr, co) in PRODUCTOS.items()]
    return pedidos, clientes, productos


def escribir(nombre, filas):
    with open(nombre, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=list(filas[0]),
                                  delimiter=";")
        escritor.writeheader()
        escritor.writerows(filas)
    print(f"Escritas {len(filas)} filas en {nombre}")


def main():
    pedidos, clientes, productos = generar(np.random.default_rng(SEMILLA))
    escribir("pedidos_tienda_2.csv", pedidos)
    escribir("clientes_tienda_2.csv", clientes)
    escribir("productos_tienda_2.csv", productos)


if __name__ == "__main__":
    main()
