# ============================================================
#   SISTEMA DE GESTIÓN - TIENDA DE VIDEOJUEGOS
# ============================================================

# ── Datos iniciales ────────────────────────────────
videojuegos = {
    "VG001": {
        "nombre": "FIFA 26",
        "plataforma": "PlayStation 5",
        "precio": 250000,
        "cantidad": 10
    },
    "VG002": {
        "nombre": "Zelda: Breath of the Wild",
        "plataforma": "Nintendo Switch",
        "precio": 220000,
        "cantidad": 5
    },
    "VG003": {
        "nombre": "Forza Horizon 5",
        "plataforma": "Xbox Series X",
        "precio": 210000,
        "cantidad": 8
    }
}

# Historial de ventas (reto adicional #4)
historial_ventas = []



#   FUNCIONES PRINCIPALES

def agregar_videojuego(videojuegos):
    """Solicita datos y agrega un nuevo videojuego al inventario."""
    print("\n── Agregar videojuego ──────────────────────────")

    # Código único
    while True:
        codigo = input("Código (ej. VG004): ").strip().upper()
        if not codigo:
            print("  ✗ El código no puede estar vacío.")
        elif codigo in videojuegos:
            print(f"  ✗ El código '{codigo}' ya existe. Use uno diferente.")
        else:
            break

    nombre = input("Nombre del videojuego: ").strip()
    if not nombre:
        nombre = "Sin nombre"

    # Plataforma con opciones válidas
    plataformas = ["PC", "PlayStation 5", "PlayStation 4", "Xbox Series X", "Xbox One", "Nintendo Switch"]
    print("  Plataformas disponibles:")
    for i, p in enumerate(plataformas, 1):
        print(f"    {i}. {p}")
    while True:
        opcion = input("  Seleccione plataforma (1-6): ").strip()
        if opcion.isdigit() and 1 <= int(opcion) <= len(plataformas):
            plataforma = plataformas[int(opcion) - 1]
            break
        print("  ✗ Opción no válida.")

    # Precio mayor a cero
    while True:
        try:
            precio = float(input("Precio unitario ($): ").strip())
            if precio <= 0:
                print("  ✗ El precio debe ser mayor que cero.")
            else:
                break
        except ValueError:
            print("  ✗ Ingrese un número válido.")

    # Cantidad mayor a cero
    while True:
        try:
            cantidad = int(input("Cantidad en inventario: ").strip())
            if cantidad <= 0:
                print("  ✗ La cantidad debe ser mayor que cero.")
            else:
                break
        except ValueError:
            print("  ✗ Ingrese un número entero válido.")

    videojuegos[codigo] = {
        "nombre": nombre,
        "plataforma": plataforma,
        "precio": precio,
        "cantidad": cantidad
    }
    print(f"\n  ✓ Videojuego '{nombre}' agregado con código {codigo}.")


# ────────────────────────────────────────────────────────────
def mostrar_inventario(videojuegos):
    """Imprime todos los videojuegos registrados."""
    print("\n── Inventario ──────────────────────────────────")
    if not videojuegos:
        print("  No hay videojuegos registrados.")
        return

    print(f"  {'CÓDIGO':<8} {'NOMBRE':<30} {'PLATAFORMA':<20} {'PRECIO':>12} {'CANT':>6}")
    print("  " + "─" * 78)
    for codigo, datos in videojuegos.items():
        alerta = " ⚠" if datos["cantidad"] < 3 else ""
        print(
            f"  {codigo:<8} {datos['nombre']:<30} {datos['plataforma']:<20} "
            f"${datos['precio']:>11,.0f} {datos['cantidad']:>5}{alerta}"
        )
    print(f"\n  Total: {len(videojuegos)} videojuego(s)  |  ⚠ = stock bajo (<3)")


# ────────────────────────────────────────────────────────────
def buscar_videojuego(videojuegos):
    """Busca y muestra la información de un videojuego por código."""
    print("\n── Buscar videojuego ───────────────────────────")
    codigo = input("Ingrese el código: ").strip().upper()

    if codigo in videojuegos:
        datos = videojuegos[codigo]
        print(f"\n  Código    : {codigo}")
        print(f"  Nombre    : {datos['nombre']}")
        print(f"  Plataforma: {datos['plataforma']}")
        print(f"  Precio    : ${datos['precio']:,.0f}")
        print(f"  Cantidad  : {datos['cantidad']} unidades")
    else:
        print(f"  ✗ No se encontró ningún videojuego con el código '{codigo}'.")


# ────────────────────────────────────────────────────────────
def actualizar_precio(videojuegos):
    """Modifica el precio de un videojuego existente."""
    print("\n── Actualizar precio ───────────────────────────")
    codigo = input("Ingrese el código del videojuego: ").strip().upper()

    if codigo not in videojuegos:
        print(f"  ✗ No se encontró el código '{codigo}'.")
        return

    datos = videojuegos[codigo]
    print(f"  Videojuego: {datos['nombre']}")
    print(f"  Precio actual: ${datos['precio']:,.0f}")

    while True:
        try:
            nuevo_precio = float(input("Nuevo precio ($): ").strip())
            if nuevo_precio <= 0:
                print("  ✗ El precio debe ser mayor que cero.")
            else:
                break
        except ValueError:
            print("  ✗ Ingrese un número válido.")

    precio_anterior = datos["precio"]
    datos["precio"] = nuevo_precio
    print(f"  ✓ Precio actualizado: ${precio_anterior:,.0f}  →  ${nuevo_precio:,.0f}")


# ────────────────────────────────────────────────────────────
def registrar_venta(videojuegos):
    """Registra una venta, descuenta inventario y muestra la factura."""
    print("\n── Registrar venta ─────────────────────────────")
    codigo = input("Ingrese código del videojuego: ").strip().upper()

    if codigo not in videojuegos:
        print(f"  ✗ No se encontró el código '{codigo}'.")
        return

    datos = videojuegos[codigo]
    print(f"  Videojuego : {datos['nombre']}")
    print(f"  Disponibles: {datos['cantidad']} unidades  |  Precio: ${datos['precio']:,.0f}")

    while True:
        try:
            cantidad = int(input("Ingrese cantidad a vender: ").strip())
            if cantidad <= 0:
                print("  ✗ La cantidad debe ser mayor que cero.")
            elif cantidad > datos["cantidad"]:
                print(f"  ✗ Stock insuficiente. Disponibles: {datos['cantidad']}.")
            else:
                break
        except ValueError:
            print("  ✗ Ingrese un número entero válido.")

    subtotal = datos["precio"] * cantidad

    # Reto adicional #3: descuento del 10% en ventas > $500.000
    descuento = 0
    if subtotal > 500000:
        descuento = subtotal * 0.10
        total = subtotal - descuento
        mensaje_descuento = f"  Descuento 10%: -${descuento:,.0f}"
    else:
        total = subtotal
        mensaje_descuento = ""

    # Descontar del inventario
    datos["cantidad"] -= cantidad

    # Guardar en historial (reto adicional #4)
    historial_ventas.append({
        "codigo": codigo,
        "nombre": datos["nombre"],
        "cantidad": cantidad,
        "precio_unitario": datos["precio"],
        "total": total
    })

    # Imprimir factura
    print("\n  ┌─────────────────────────────────────────┐")
    print("  │              FACTURA                    │")
    print("  ├─────────────────────────────────────────┤")
    print(f"  │  Juego         : {datos['nombre'][:24]:<24}│")
    print(f"  │  Precio unit.  : ${datos['precio']:>20,.0f}  │")
    print(f"  │  Cantidad      : {cantidad:>22}  │")
    if descuento > 0:
        print(f"  │  Subtotal      : ${subtotal:>20,.0f}  │")
        print(f"  │  Descuento 10% : -${descuento:>19,.0f}  │")
    print("  ├─────────────────────────────────────────┤")
    print(f"  │  TOTAL         : ${total:>20,.0f}  │")
    print("  └─────────────────────────────────────────┘")
    print(f"\n  ✓ Venta registrada. Stock restante: {datos['cantidad']} unidades.")


# ────────────────────────────────────────────────────────────
def mostrar_estadisticas(videojuegos):
    """Muestra estadísticas generales del inventario."""
    print("\n── Estadísticas ────────────────────────────────")
    if not videojuegos:
        print("  No hay datos para mostrar.")
        return

    total_registros = len(videojuegos)
    valor_total = sum(d["precio"] * d["cantidad"] for d in videojuegos.values())
    promedio_precio = sum(d["precio"] for d in videojuegos.values()) / total_registros

    mas_costoso = max(videojuegos, key=lambda c: videojuegos[c]["precio"])
    mayor_stock = max(videojuegos, key=lambda c: videojuegos[c]["cantidad"])

    print(f"  Total de videojuegos registrados : {total_registros}")
    print(f"  Valor total del inventario       : ${valor_total:,.0f}")
    print(f"  Promedio de precios              : ${promedio_precio:,.0f}")
    print(f"  Videojuego más costoso           : {videojuegos[mas_costoso]['nombre']} (${videojuegos[mas_costoso]['precio']:,.0f})")
    print(f"  Mayor cantidad disponible        : {videojuegos[mayor_stock]['nombre']} ({videojuegos[mayor_stock]['cantidad']} unidades)")

    # Reto adicional #2: stock bajo
    bajo_stock = [c for c, d in videojuegos.items() if d["cantidad"] < 3]
    if bajo_stock:
        print("\n  ⚠  Videojuegos con stock bajo (<3 unidades):")
        for c in bajo_stock:
            print(f"     • [{c}] {videojuegos[c]['nombre']} — {videojuegos[c]['cantidad']} unidad(es)")

    # Reto adicional #5: videojuego más vendido
    if historial_ventas:
        ventas_por_codigo = {}
        for venta in historial_ventas:
            ventas_por_codigo[venta["codigo"]] = (
                ventas_por_codigo.get(venta["codigo"], 0) + venta["cantidad"]
            )
        mas_vendido_codigo = max(ventas_por_codigo, key=ventas_por_codigo.get)
        nombre_mv = videojuegos[mas_vendido_codigo]["nombre"] if mas_vendido_codigo in videojuegos else mas_vendido_codigo
        print(f"\n   Videojuego más vendido: {nombre_mv} ({ventas_por_codigo[mas_vendido_codigo]} unidades vendidas)")


# ────────────────────────────────────────────────────────────
def eliminar_videojuego(videojuegos):
    """Elimina un videojuego del inventario por su código."""
    print("\n── Eliminar videojuego ─────────────────────────")
    codigo = input("Ingrese el código del videojuego a eliminar: ").strip().upper()

    if codigo not in videojuegos:
        print(f"  ✗ No se encontró el código '{codigo}'.")
        return

    nombre = videojuegos[codigo]["nombre"]
    confirmacion = input(f"  ¿Eliminar '{nombre}'? (s/n): ").strip().lower()
    if confirmacion == "s":
        del videojuegos[codigo]
        print(f"  ✓ Videojuego '{nombre}' eliminado correctamente.")
    else:
        print("  Operación cancelada.")


# ────────────────────────────────────────────────────────────
# RETO ADICIONAL #1: Buscar por plataforma
def buscar_por_plataforma(videojuegos):
    """Muestra todos los videojuegos de una plataforma específica."""
    print("\n── Buscar por plataforma ───────────────────────")
    plataforma = input("Ingrese la plataforma (ej. Nintendo Switch): ").strip()
    resultados = {c: d for c, d in videojuegos.items()
                  if plataforma.lower() in d["plataforma"].lower()}
    if resultados:
        print(f"\n  Resultados para '{plataforma}':")
        for codigo, datos in resultados.items():
            print(f"  [{codigo}] {datos['nombre']} — ${datos['precio']:,.0f} — {datos['cantidad']} uds.")
    else:
        print(f"  ✗ No se encontraron videojuegos para '{plataforma}'.")


# ════════════════════════════════════════════════════════════
#   MENÚ PRINCIPAL
# ════════════════════════════════════════════════════════════

def menu():
    """Muestra el menú principal y gestiona la navegación."""
    opciones = {
        "1": ("Agregar videojuego",       agregar_videojuego),
        "2": ("Mostrar inventario",        mostrar_inventario),
        "3": ("Buscar por código",         buscar_videojuego),
        "4": ("Actualizar precio",         actualizar_precio),
        "5": ("Registrar venta",           registrar_venta),
        "6": ("Mostrar estadísticas",      mostrar_estadisticas),
        "7": ("Eliminar videojuego",       eliminar_videojuego),
        "8": ("Buscar por plataforma",     buscar_por_plataforma),
        "9": ("Salir",                     None),
    }

    while True:
        print("\n" + "=" * 40)
        print("      TIENDA DE VIDEOJUEGOS  ")
        print("=" * 40)
        for num, (descripcion, _) in opciones.items():
            print(f"  {num}. {descripcion}")
        print("=" * 40)

        opcion = input("Seleccione una opción: ").strip()

        if opcion not in opciones:
            print("  ✗ Opción no válida. Intente de nuevo.")
            continue

        descripcion, funcion = opciones[opcion]

        if opcion == "9":
            print("\n  ¡Hasta luego! Gracias por usar el sistema. 👋\n")
            break

        funcion(videojuegos)

        input("\n  Presione Enter para continuar...")


if __name__ == "__main__":
    menu()