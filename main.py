from datetime import date

from src.repositorio import RepositorioLoteria
from src.servicio import ServicioLoteria


def mostrar_menu():
    print("\n" + "=" * 45)
    print("   SISTEMA DE GESTIÓN DE LOTERÍA")
    print("=" * 45)
    print("1. Registrar número de lotería")
    print("2. Actualizar número de lotería")
    print("3. Borrar número de lotería")
    print("4. Listar números de lotería")
    print("5. Salir")
    print("-" * 45)


def leer_fecha(mensaje: str) -> date:
    while True:
        texto = input(mensaje)
        try:
            return date.fromisoformat(texto)
        except ValueError:
            print("Formato inválido. Use AAAA-MM-DD.")


def main():
    repo = RepositorioLoteria()
    servicio = ServicioLoteria(repo)

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            print("\n--- Registrar Número ---")
            numero = input("Número (4 dígitos): ").strip()
            serie = input("Serie (3 caracteres): ").strip()
            fecha = leer_fecha("Fecha del sorteo (AAAA-MM-DD): ")
            premio = float(input("Premio ($): "))
            try:
                n = servicio.registrar_numero(numero, serie, fecha, premio)
                print(f"Registrado exitosamente con ID: {n.id}")
            except ValueError as e:
                print(f"Error: {e}")

        elif opcion == "2":
            print("\n--- Actualizar Número ---")
            id_num = int(input("ID del número a actualizar: "))
            existente = servicio.obtener_numero(id_num)
            if not existente:
                print("No se encontró el número con ese ID.")
                continue
            print(f"Actual: {existente}")
            numero = input(f"Nuevo número [{existente.numero}]: ").strip() or existente.numero
            serie = input(f"Nueva serie [{existente.serie}]: ").strip() or existente.serie
            premio = input(f"Nuevo premio [{existente.premio}]: ").strip()
            premio = float(premio) if premio else existente.premio
            ganador = input(f"¿Ganador? (s/n) [{('s' if existente.ganador else 'n')}]: ").strip().lower()
            ganador = ganador == "s" if ganador else existente.ganador
            try:
                servicio.actualizar_numero(id_num, numero=numero, serie=serie, premio=premio, ganador=ganador)
                print("Actualizado exitosamente.")
            except ValueError as e:
                print(f"Error: {e}")

        elif opcion == "3":
            print("\n--- Borrar Número ---")
            id_num = int(input("ID del número a borrar: "))
            if servicio.borrar_numero(id_num):
                print("Borrado exitosamente.")
            else:
                print("No se encontró el número con ese ID.")

        elif opcion == "4":
            print("\n--- Listado de Números ---")
            numeros = servicio.listar_numeros()
            if not numeros:
                print("No hay números registrados.")
            else:
                print(f"{'ID':<5} {'Número':<8} {'Serie':<6} {'Fecha':<12} {'Premio':>12} {'Ganador':<8}")
                print("-" * 55)
                for n in numeros:
                    print(f"{n.id:<5} {n.numero:<8} {n.serie:<6} {n.fecha_sorteo} {n.premio:>12,.0f} {'Sí' if n.ganador else 'No':<8}")

        elif opcion == "5":
            print("¡Hasta luego!")
            break

        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()
