class Controlador_farmacia:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

    def ejecutar(self):
        v = self.vista
        v.btn_agregar.clicked.connect(self.registrar_medicamento)
        v.btn_dispensar.clicked.connect(self.dispensar)
        v.btn_buscar.clicked.connect(self.buscar_por_nombre)
        v.btn_anular.clicked.connect(self.anular_dispensacion)
        v.btn_reporte.clicked.connect(self.reporte_general)
        v.btn_limpiar.clicked.connect(v.limpiar)

        self.mostrar_medicamentos()
        self.mostrar_dispensaciones()

    def registrar_medicamento(self):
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
                self.mostrar_medicamentos()
        except ValueError:
            self.vista.error("Datos ingresados incorrectamente")

    def mostrar_medicamentos(self):
        lista = self.modelo.mostrar_lista()
        self.vista.mostrar_medicamentos(lista or [])

    def dispensar(self):
        try:
            datos = self.vista.solicitar_dispensacion()
            if datos:
                codigo, cantidad = datos
                mensaje = self.modelo.dispensar(codigo, cantidad)
                self.vista.mostrar_mensaje(mensaje)
                self.mostrar_medicamentos()
                self.mostrar_dispensaciones()
        except ValueError:
            self.vista.error("Datos ingresados incorrectamente")

    def buscar_por_nombre(self):
        nombre = self.vista.solicitar_nombre()
        if not nombre:
            self.mostrar_medicamentos()
            return
        resultado = self.modelo.buscar_por_nombre(nombre)
        if resultado is None:
            self.vista.mostrar_mensaje("No se encontraron medicamentos")
        else:
            self.vista.mostrar_medicamentos(resultado)

    def anular_dispensacion(self):
        try:
            numero = self.vista.solicitar_numero_dispensacion()
            if numero is not None:
                mensaje = self.modelo.anular_dispensacion(numero)
                self.vista.mostrar_mensaje(mensaje)
                self.mostrar_medicamentos()
                self.mostrar_dispensaciones()
        except ValueError:
            self.vista.error("Datos ingresados incorrectamente")

    def mostrar_dispensaciones(self):
        lista = self.modelo.mostrar_dispensaciones()
        self.vista.mostrar_dispensaciones(lista or [])

    def reporte_general(self):
        reporte = self.modelo.reporte_general()
        self.vista.mostrar_reporte(reporte)