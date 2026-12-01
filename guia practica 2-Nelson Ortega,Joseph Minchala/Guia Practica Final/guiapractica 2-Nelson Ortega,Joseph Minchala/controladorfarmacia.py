class Controlador_farmacia:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

    def ejecutar(self):
        while True:
            opcion = self.vista.menu()
            if opcion == "1":
                try:
                    datos = self.vista.solicitar_medicamento(
                        self.modelo.validar_nombre,
                        self.modelo.validar_precio,
                        self.modelo.validar_unidades,
                    )
                    if datos:
                        nombre, precio, unidades, controlado = datos
                        mensaje = self.modelo.registrar_medicamento(nombre, precio, unidades, controlado)
                        self.vista.mostrar_mensaje(mensaje)
                except ValueError:
                    self.vista.error("Datos ingresados incorrectamente")

            elif opcion == "2":
                lista = self.modelo.mostrar_lista()
                if lista is None:
                    self.vista.mostrar_mensaje("lista vacia")
                else:
                    self.vista.mostrar_medicamentos(lista)

            elif opcion == "3":
                try:
                    codigo, cantidad = self.vista.solicitar_dispensacion()
                    mensaje = self.modelo.dispensar(codigo, cantidad)
                    self.vista.mostrar_mensaje(mensaje)
                except ValueError:
                    self.vista.error("Datos ingresados incorrectamente")

            elif opcion == "4":
                nombre = self.vista.solicitar_nombre()
                resultado = self.modelo.buscar_por_nombre(nombre)
                if resultado is None:
                    self.vista.mostrar_mensaje("no se encontraron medicamentos")
                else:
                    self.vista.mostrar_medicamentos(resultado)

            elif opcion == "5":
                try:
                    numero = self.vista.solicitar_numero_dispensacion()
                    mensaje = self.modelo.anular_dispensacion(numero)
                    self.vista.mostrar_mensaje(mensaje)
                except ValueError:
                    self.vista.error("Datos ingresados incorrectamente")

            elif opcion == "6":
                lista = self.modelo.mostrar_dispensaciones()
                if lista is None:
                    self.vista.mostrar_mensaje("no hay dispensaciones")
                else:
                    self.vista.mostrar_dispensaciones(lista)

            elif opcion == "7":
                reporte = self.modelo.reporte_general()
                self.vista.mostrar_reporte(reporte)

            elif opcion == "8":
                self.modelo.guardar()
                self.vista.mostrar_salir()
                break

            else:
                self.vista.mostrar_invalido()