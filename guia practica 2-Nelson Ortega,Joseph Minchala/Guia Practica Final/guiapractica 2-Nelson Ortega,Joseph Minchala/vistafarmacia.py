class Vista_Farmacia:
    def menu(self):
        print("=== FARMACIA DEL BARRIO ===\n")
        print("1. Registrar medicamento")
        print("2. Mostrar medicamentos")
        print("3. Dispensar")
        print("4. Buscar por nombre")
        print("5. Anular dispensación")
        print("6. Mostrar dispensaciones")
        print("7. Reporte general")
        print("8. Salir ")

        eleccion = input("elija una opcion del (1 al 8): ")
        return eleccion

    def solicitar_medicamento(self, validar_nombre, validar_precio, validar_unidades):
        nombre = input("Nombre del medicamento: ")
        error = validar_nombre(nombre)
        if error:
            self.mostrar_mensaje(error)
            return None

        precio = float(input("Precio: "))
        error = validar_precio(precio)
        if error:
            self.mostrar_mensaje(error)
            return None

        unidades = int(input("Unidades: "))
        error = validar_unidades(unidades)
        if error:
            self.mostrar_mensaje(error)
            return None

        controlado = input("Controlado (si/no): ")
        return nombre, precio, unidades, controlado

    def solicitar_dispensacion(self):
        codigo = int(input("Código del medicamento: "))
        cantidad = int(input("Cantidad a dispensar: "))
        return codigo, cantidad

    def solicitar_nombre(self):
        return input("Nombre a buscar: ")

    def solicitar_numero_dispensacion(self):
        numero = int(input("Número de dispensación a anular: "))
        return numero

    def mostrar_medicamentos(self, medicamentos):
        print("--- LISTA DE MEDICAMENTOS ---\n")
        for med in medicamentos:
            print(med)

    def mostrar_dispensaciones(self, dispensaciones):
        print("--- LISTA DE DISPENSACIONES ---\n")
        for disp in dispensaciones:
            print(disp)

    def mostrar_reporte(self, reporte):
        medicamentos, unidades, valor, activas, anuladas, recaudado = reporte
        print("--- REPORTE GENERAL ---\n")
        print(f"Medicamentos registrados: {medicamentos}")
        print(f"Unidades en inventario: {unidades}")
        print(f"Valor del inventario: ${valor:.2f}")
        print(f"Dispensaciones activas: {activas}")
        print(f"Dispensaciones anuladas: {anuladas}")
        print(f"Total recaudado (solo activas): ${recaudado:.2f}")

    def mostrar_mensaje(self, mensaje):
        print(mensaje)

    def error(self, mensaje):
        print("Error:", mensaje)

    def mostrar_salir(self):
        print("chao")

    def mostrar_invalido(self):
        print("dato invalido")
