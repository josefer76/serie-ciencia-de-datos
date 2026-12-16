"""Genera los pedidos de la tienda de Doña Marta en una app de domicilios.

Tomo 2 (Herramientas Python para Data Science), Capítulo 6, taller
integrador. Los datos NO pertenecen a ninguna empresa ni persona, y la
aplicación de domicilios no es ninguna aplicación real: los crea este
programa con una semilla fija, de modo que cualquiera que lo ejecute obtiene
exactamente el mismo archivo.

La historia: desde el 1 de junio de 2026, Doña Marta también vende sus 12
productos por una aplicación de domicilios. La aplicación le entrega un
archivo con su propio formato, distinto del de la tienda:

  pedidos_app_domicilios.csv  pedidos del 1 de junio al 31 de octubre de 2026,
                              separados por coma, texto en UTF-8.

Columnas:
  id_orden          código de la orden en la aplicación
  fecha_hora        fecha y hora de la orden (aaaa-mm-dd hh:mm)
  usuario_app       código del comprador en la aplicación (la aplicación no
                    comparte nombres ni teléfonos)
  ciudad            ciudad de entrega
  producto          nombre del producto en el catálogo de la aplicación
  cantidad          unidades
  precio            precio unitario cobrado, como texto ("$45.000")
  comision          comisión que cobra la aplicación, como texto ("18%")
  valor_domicilio   lo que paga el comprador por el domicilio; se lo queda la
                    aplicación, no la tienda
  estado            entregado, cancelado o en camino
  minutos_entrega   minutos entre la orden y la entrega
  calificacion      estrellas que dio el comprador (1 a 5), si calificó

Problemas que se introducen a propósito, para practicar:
  - precios y comisiones guardados como texto, con "$", "." y "%",
  - nombres de producto distintos de los de la tienda, a veces en mayúsculas
    o con espacios de más; ciudades en mayúsculas y sin tildes,
  - filas exportadas dos veces (idénticas),
  - órdenes que aparecen dos veces porque la aplicación exportó también la
    actualización de su estado (la fila más reciente va después),
  - órdenes canceladas (no son ventas) y órdenes "en camino" el último día,
  - algunos precios en $0,
  - tiempos de entrega negativos o imposibles, y tiempos que faltan sin
    motivo (además de los que faltan con motivo: las canceladas),
  - la comisión sube del 18 % al 20 % el 1 de septiembre de 2026.
"""
import csv
from datetime import date, datetime, timedelta

import numpy as np

SEMILLA = 20261130
INICIO = date(2026, 6, 1)
FIN = date(2026, 10, 31)
ORDENES_POR_DIA_BASE = 9

# producto de la tienda: (nombre en la app, precio en pesos)
CATALOGO_APP = {
    "camisa": ("Camisa básica", 45000),
    "jean": ("Jean clásico", 120000),
    "chaqueta": ("Chaqueta impermeable", 230000),
    "medias": ("Medias (par)", 15000),
    "gorra": ("Gorra", 35000),
    "sarten": ("Sartén antiadherente", 89000),
    "olla": ("Olla 3 litros", 75000),
    "toalla": ("Toalla de baño", 32000),
    "cojin": ("Cojín decorativo", 28000),
    "audifonos": ("Audífonos bluetooth", 150000),
    "cargador": ("Cargador USB-C", 45000),
    "parlante": ("Parlante portátil", 210000),
}
# En la app se piden más cosas pequeñas y de electrónica que en la tienda.
PESOS_PRODUCTO = [10, 5, 2, 10, 7, 4, 4, 7, 6, 9, 14, 4]
CIUDADES = ["BOGOTA", "MEDELLIN", "CALI", "CARTAGENA", "BARRANQUILLA"]
PESOS_CIUDAD = [42, 26, 14, 10, 8]
# Minutos de entrega típicos en cada ciudad.
MINUTOS_CIUDAD = {"BOGOTA": 48, "MEDELLIN": 40, "CALI": 36,
                  "CARTAGENA": 33, "BARRANQUILLA": 35}
# Probabilidad de que la orden llegue a cada hora del día (0 a 23).
PESOS_HORA = [0, 0, 0, 0, 0, 0, 1, 2, 3, 4, 5, 7, 10, 10, 7, 5, 5, 6, 9,
              11, 10, 7, 4, 2]
NUMERO_USUARIOS = 1500


def factor_dia(dia):
    """Más órdenes los fines de semana y a medida que la app se conoce."""
    semana = [0.85, 0.85, 0.9, 0.95, 1.15, 1.35, 1.2][dia.weekday()]
    crecimiento = 0.6 + 0.9 * (dia - INICIO).days / (FIN - INICIO).days
    return semana * crecimiento


def pesos_texto(valor):
    """45000 -> "$45.000", como lo escribe la aplicación."""
    return "$" + f"{valor:,}".replace(",", ".")


def generar(rng):
    """Devuelve la lista de órdenes como diccionarios."""
    productos = list(CATALOGO_APP)
    p_producto = np.array(PESOS_PRODUCTO) / sum(PESOS_PRODUCTO)
    p_ciudad = np.array(PESOS_CIUDAD) / sum(PESOS_CIUDAD)
    p_hora = np.array(PESOS_HORA) / sum(PESOS_HORA)
    # Cada usuario de la app vive en una ciudad; unos compran más que otros.
    ciudad_usuario = rng.choice(CIUDADES, size=NUMERO_USUARIOS, p=p_ciudad)
    peso_usuario = rng.pareto(1.5, size=NUMERO_USUARIOS) + 1
    peso_usuario /= peso_usuario.sum()
    codigos_usuario = rng.choice(np.arange(10000, 99999), NUMERO_USUARIOS,
                                 replace=False)

    ordenes = []
    dia = INICIO
    while dia <= FIN:
        for _ in range(rng.poisson(ORDENES_POR_DIA_BASE * factor_dia(dia))):
            usuario = rng.choice(NUMERO_USUARIOS, p=peso_usuario)
            ciudad = str(ciudad_usuario[usuario])
            producto = str(rng.choice(productos, p=p_producto))
            nombre_app, precio = CATALOGO_APP[producto]
            hora = int(rng.choice(24, p=p_hora))
            momento = datetime(dia.year, dia.month, dia.day, hora,
                               int(rng.integers(0, 60)))
            comision = "18%" if dia < date(2026, 9, 1) else "20%"
            estado = "cancelado" if rng.random() < 0.06 else "entregado"
            if estado == "entregado":
                pico = 1.25 if hora in (12, 13, 19, 20) else 1.0
                minutos = round(MINUTOS_CIUDAD[ciudad] * pico
                                * rng.lognormal(0, 0.3))
                # Las entregas lentas reciben peores calificaciones.
                if rng.random() < 0.55:
                    estrellas = 5 - (minutos > 45) - (minutos > 65) \
                        - (minutos > 90) - int(rng.random() < 0.15)
                    calificacion = str(max(1, min(5, estrellas)))
                else:
                    calificacion = ""
                minutos_txt = str(minutos)
            else:
                minutos_txt, calificacion = "", ""
            ordenes.append({
                "fecha_hora": momento,
                "usuario_app": f"U{codigos_usuario[usuario]}",
                "ciudad": ciudad,
                "producto": nombre_app,
                "cantidad": str(int(rng.choice([1, 1, 1, 1, 2, 2, 3]))),
                "precio": pesos_texto(precio),
                "comision": comision,
                "valor_domicilio": pesos_texto(
                    int(rng.choice([4900, 5900, 6900, 7900]))),
                "estado": estado,
                "minutos_entrega": minutos_txt,
                "calificacion": calificacion,
            })
        dia += timedelta(days=1)

    ordenes.sort(key=lambda o: o["fecha_hora"])
    for i, orden in enumerate(ordenes, start=1):
        orden_con_id = {"id_orden": f"AD-{i:06d}"}
        orden_con_id.update(orden)
        ordenes[i - 1] = orden_con_id
    n = len(ordenes)

    # Las órdenes de la noche del último día siguen en camino.
    ultimo = datetime(2026, 10, 31, 20, 0)
    for orden in ordenes:
        if orden["fecha_hora"] >= ultimo and orden["estado"] == "entregado":
            orden["estado"] = "en camino"
            orden["minutos_entrega"], orden["calificacion"] = "", ""

    def posiciones(cuantas, candidatas=None):
        candidatas = range(n) if candidatas is None else candidatas
        return rng.choice(list(candidatas), size=cuantas, replace=False)

    entregadas = [i for i, o in enumerate(ordenes)
                  if o["estado"] == "entregado"]
    # Nombres escritos de otra forma.
    for i in posiciones(70):
        ordenes[i]["producto"] = ordenes[i]["producto"].upper()
    for i in posiciones(40):
        ordenes[i]["producto"] = ordenes[i]["producto"] + "  "
    # Precios en $0 (un error de la aplicación al aplicar una promoción).
    for i in posiciones(6, entregadas):
        ordenes[i]["precio"] = "$0"
    # Tiempos de entrega imposibles o que faltan sin motivo.
    for i in posiciones(5, entregadas):
        ordenes[i]["minutos_entrega"] = str(-int(rng.integers(5, 60)))
    for i in posiciones(4, entregadas):
        ordenes[i]["minutos_entrega"] = str(int(rng.integers(1440, 3000)))
    for i in posiciones(20, entregadas):
        ordenes[i]["minutos_entrega"] = ""

    # Actualizaciones de estado: la orden aparece primero "en camino" y,
    # más abajo en el archivo, con su estado final.
    actualizadas = sorted(posiciones(35, range(n - 200)))
    viejas = {}
    for i in actualizadas:
        vieja = dict(ordenes[i])
        vieja["estado"] = "en camino"
        vieja["minutos_entrega"], vieja["calificacion"] = "", ""
        viejas[i] = vieja
    filas = []
    for i, orden in enumerate(ordenes):
        if i in viejas:
            filas.append(viejas[i])
        filas.append(orden)
    # Filas exportadas dos veces, idénticas.
    repetidas = [dict(filas[i]) for i in rng.choice(len(filas), 25,
                                                    replace=False)]
    for fila in repetidas:
        filas.insert(filas.index(fila) + 1, fila)

    for fila in filas:
        fila["fecha_hora"] = fila["fecha_hora"].strftime("%Y-%m-%d %H:%M")
    return filas


def main():
    filas = generar(np.random.default_rng(SEMILLA))
    nombre = "pedidos_app_domicilios.csv"
    with open(nombre, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=list(filas[0]))
        escritor.writeheader()
        escritor.writerows(filas)
    print(f"Escritas {len(filas)} filas en {nombre}")


if __name__ == "__main__":
    main()
