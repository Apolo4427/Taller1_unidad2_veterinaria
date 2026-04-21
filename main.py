from decimal import Decimal
from models import Cliente, Mascota, Veterinario, Tratamiento, Consulta, Factura, PagoEfectivo, PagoTarjeta

def mostrar_menu():
    print("\n--- SISTEMA DE GESTIÓN VETERINARIA ---")
    print("1. Crear Cliente")
    print("2. Registrar Mascota a un Cliente")
    print("3. Crear Veterinario")
    print("4. Iniciar Consulta (y agregar tratamientos)")
    print("5. Generar y Pagar Factura")
    print("6. Salir")
    return input("Seleccione una opción: ")

def main():
    # Simulamos una base de datos en memoria
    db_clientes: list[Cliente] = []
    db_veterinarios: list[Veterinario] = []
    db_consultas: list[Consulta] = []

    while True:
        opcion = mostrar_menu()

        if opcion == "1":
            nombre = input("Nombre del cliente: ")
            doc = input("Documento del cliente: ")
            nuevo_cliente = Cliente(nombre=nombre, documento=doc)
            db_clientes.append(nuevo_cliente)
            print(f"\n[ÉXITO] Cliente {nombre} creado.")

        elif opcion == "2":
            if not db_clientes:
                print("\n[ERROR] Primero debe crear un cliente.")
                continue
            
            print("\nClientes disponibles:")
            for i, c in enumerate(db_clientes):
                print(f"{i}. {c.nombre} (Doc: {c.documento})")
            idx_cliente = int(input("Seleccione el ID del cliente: "))
            
            nombre_mascota = input("Nombre de la mascota: ")
            especie = input("Especie (ej. Perro, Gato): ")
            nueva_mascota = Mascota(nombre=nombre_mascota, especie=especie)
            
            mensaje = db_clientes[idx_cliente].add_mascota(mascota=nueva_mascota)
            print(f"\n[ÉXITO] {mensaje}")

        elif opcion == "3":
            nombre = input("Nombre del veterinario: ")
            licencia = input("Número de licencia: ")
            nuevo_vet = Veterinario(nombre=nombre, licencia=licencia)
            db_veterinarios.append(nuevo_vet)
            print(f"\n[ÉXITO] Veterinario Dr. {nombre} registrado.")

        elif opcion == "4":
            if not db_clientes or not db_veterinarios:
                print("\n[ERROR] Se requiere al menos un cliente con mascota y un veterinario.")
                continue
            
            # Buscar la primera mascota disponible (para simplificar el menú)
            mascota_seleccionada = None
            for c in db_clientes:
                if c.mascotas:
                    mascota_seleccionada = c.mascotas[0] # Tomamos la primera para agilizar
                    break
            
            if not mascota_seleccionada:
                print("\n[ERROR] Ningún cliente tiene mascotas registradas.")
                continue

            vet_seleccionado = db_veterinarios[0] # Tomamos el primer veterinario para agilizar

            print("\n" + vet_seleccionado.atender(mascota=mascota_seleccionada))
            nueva_consulta = Consulta(mascota=mascota_seleccionada, veterinario=vet_seleccionado)
            
            # Bucle interno para agregar tratamientos
            while True:
                desc = input("Ingrese descripción del tratamiento (o 'fin' para terminar): ")
                if desc.lower() == 'fin':
                    break
                costo = input("Ingrese el costo numérico: ")
                tratamiento = Tratamiento(descripcion=desc, costo=costo)
                print(nueva_consulta.add_tratamiento(tratamiento=tratamiento))
            
            db_consultas.append(nueva_consulta)
            print(f"\n[ÉXITO] Consulta #{nueva_consulta.id} finalizada y guardada.")

        elif opcion == "5":
            if not db_consultas:
                print("\n[ERROR] No hay consultas pendientes de facturación.")
                continue
            
            # Facturamos la última consulta registrada
            consulta_a_facturar = db_consultas[-1]
            factura = Factura(consulta=consulta_a_facturar)
            
            print(factura.generar())
            
            print("Seleccione método de pago para simular la prueba de Polimorfismo:")
            print("1. Efectivo")
            print("2. Tarjeta de Crédito")
            metodo = input("Opción: ")

            if metodo == "1":
                estrategia_pago = PagoEfectivo()
            else:
                num_tarjeta = input("Ingrese número de tarjeta (simulado): ")
                estrategia_pago = PagoTarjeta(numero_tarjeta=num_tarjeta)

            # Polimorfismo en acción
            print("\n" + factura.pagar(metodo_pago=estrategia_pago))
            
            # Prueba rápida cambiando el método de pago
            print("\n[TEST] Cambiando método de pago para probar Polimorfismo nuevamente...")
            estrategia_alterna = PagoEfectivo() if metodo != "1" else PagoTarjeta(numero_tarjeta="987654321000")
            print(factura.pagar(metodo_pago=estrategia_alterna))


        elif opcion == "6":
            print("\nApagando el sistema...")
            break
        else:
            print("\n[ERROR] Opción no válida.")

if __name__ == "__main__":
    main()