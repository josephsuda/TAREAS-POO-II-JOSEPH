
from datetime import datetime


class Medicamento:
    def __init__(self, codigo, nombre, precio, unidades, controlado):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.unidades = unidades
        self.controlado = controlado

    def __str__(self):
        return (
            f"Código: {self.codigo} | {self.nombre} | "
            f"Precio: ${self.precio:.2f} | Unidades: {self.unidades} | "
            f"Controlado: {self.controlado}"
        )


class Dispensacion:
    def __init__(self, numero, codigo_medicamento, cantidad, total, fecha, estado):
        self.numero = numero
        self.codigo = codigo_medicamento
        self.cantidad = cantidad
        self.total = total
        self.fecha = fecha
        self.estado = estado

    def __str__(self):
        return (
            f"N° {self.numero} | Medicamento: {self.codigo} | "
            f"Cantidad: {self.cantidad} | Total: ${self.total:.2f} | "
            f"Fecha: {self.fecha} | Estado: {self.estado}"
        )


class Farmacia:
    def __init__(self, archivo_medicamentos="medicamentos.txt", archivo_dispensaciones="dispensaciones.txt"):
        self.archivo_medicamentos = archivo_medicamentos
        self.archivo_dispensaciones = archivo_dispensaciones
        self.medicamentos = []
        self.dispensaciones = []
        self.cargar()
        self.cargar_dispensaciones()

    def cargar(self):
        self.medicamentos = []
        try:
            with open(self.archivo_medicamentos, "r", encoding="utf-8") as archivo:
                for linea in archivo:
                    if linea.strip():
                        try:
                            datos = linea.strip().split(",")
                            self.medicamentos.append(
                                Medicamento(
                                    int(datos[0]),
                                    datos[1],
                                    float(datos[2]),
                                    int(datos[3]),
                                    datos[4],
                                )
                            )
                        except (ValueError, IndexError):
                            continue  
        except FileNotFoundError:
            self.medicamentos = [
                Medicamento(1, "Paracetamol 500 mg", 0.25, 100, "no"),
                Medicamento(2, "Amoxicilina 500 mg", 0.80, 30, "si"),
                Medicamento(3, "Ibuprofeno 400 mg", 0.30, 60, "no"),
            ]
            self.guardar()

    def guardar(self):
        with open(self.archivo_medicamentos, "w", encoding="utf-8") as archivo:
            for m in self.medicamentos:
                archivo.write(f"{m.codigo},{m.nombre},{m.precio:.2f},{m.unidades},{m.controlado}\n")

    def cargar_dispensaciones(self):
        self.dispensaciones = []
        try:
            with open(self.archivo_dispensaciones, "r", encoding="utf-8") as archivo:
                for linea in archivo:
                    if linea.strip():
                        try:
                            datos = linea.strip().split(",")
                            self.dispensaciones.append(
                                Dispensacion(
                                    int(datos[0]),
                                    int(datos[1]),
                                    int(datos[2]),
                                    float(datos[3]),
                                    datos[4],
                                    datos[5],
                                )
                            )
                        except (ValueError, IndexError):
                            continue
        except FileNotFoundError:
            self.dispensaciones = []

    def guardar_dispensaciones(self):
        with open(self.archivo_dispensaciones, "w", encoding="utf-8") as archivo:
            for d in self.dispensaciones:
                archivo.write(f"{d.numero},{d.codigo},{d.cantidad},{d.total:.2f},{d.fecha},{d.estado}\n")

    def mostrar_lista(self):
        if not self.medicamentos:
            return None
        return self.medicamentos

    def validar_nombre(self, nombre):
        nombre = nombre.strip()
        if nombre == "" or "," in nombre:
            return "Error: nombre obligatorio y sin comas"

        for m in self.medicamentos:
            if m.nombre.strip().lower() == nombre.lower():
                return "Error: ya existe un medicamento con ese nombre"
    def validar_precio(self, precio):
            if precio <= 0:
                return "Error: precio debe ser mayor que 0"

    def validar_unidades(self, unidades):
        if unidades <= 0:
            return "Error: unidades deben ser mayor que 0"


    def registrar_medicamento(self, nombre, precio, unidades, controlado):
        nombre = nombre.strip()
        error = self.validar_nombre(nombre) or self.validar_precio(precio) or self.validar_unidades(unidades)
        if error:
            return error

        ctrl = controlado.strip().lower()

        ctrl = controlado.strip().lower()
        if ctrl in ("sí", "si"):
            ctrl = "si"
        elif ctrl == "no":
            ctrl = "no"
        else:
            return "Error: controlado debe ser si o no"

        nuevo_codigo = max((m.codigo for m in self.medicamentos), default=0) + 1
        nuevo = Medicamento(nuevo_codigo, nombre, precio, unidades, ctrl)
        self.medicamentos.append(nuevo)
        self.guardar()
        return f"Medicamento registrado con código {nuevo_codigo}"

    def registrar_medicamento(self, nombre, precio, unidades, controlado):
        nombre = nombre.strip()
        if nombre == "" or "," in nombre:
            return "Error: nombre obligatorio y sin comas"
        
        for m in self.medicamentos:
         if m.nombre.strip().lower() == nombre.lower():
            return "Error: ya existe un medicamento con ese nombre"
         
        if precio <= 0:
            return "Error: precio debe ser mayor que 0"
        if unidades <= 0:
            return "Error: unidades deben ser mayor que 0"

        ctrl = controlado.strip().lower()
        if ctrl in ("sí", "si"):
            ctrl = "si"
        elif ctrl == "no":
            ctrl = "no"
        else:
            return "Error: controlado debe ser si o no"

        nuevo_codigo = max((m.codigo for m in self.medicamentos), default=0) + 1
        nuevo = Medicamento(nuevo_codigo, nombre, precio, unidades, ctrl)
        self.medicamentos.append(nuevo)
        self.guardar()
        return f"Medicamento registrado con código {nuevo_codigo}"

    def dispensar(self, codigo, cantidad):
        if cantidad <= 0:
            return "Error: la cantidad debe ser mayor que 0"

        medicamento = None
        for m in self.medicamentos:
            if m.codigo == codigo:
                medicamento = m

        if medicamento is None:
            return "Error: no existe un medicamento con ese código"
        if cantidad > medicamento.unidades:
            return f"Error: unidades insuficientes (disponibles: {medicamento.unidades})"
        if medicamento.controlado == "si" and cantidad > 2:
            return "Error: medicamento controlado, máximo 2 unidades por dispensación"

        total = medicamento.precio * cantidad
        numero = max((d.numero for d in self.dispensaciones), default=0) + 1
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M")

        medicamento.unidades -= cantidad
        self.dispensaciones.append(Dispensacion(numero, codigo, cantidad, total, fecha, "activa"))
        self.guardar()
        self.guardar_dispensaciones()
        return f"Dispensación {numero} registrada. Total: ${total:.2f}"

    def buscar_por_nombre(self, texto):
        texto = texto.strip().lower()
        encontrados = []
        for m in self.medicamentos:
            if texto in m.nombre.lower():
                encontrados.append(m)
        if not encontrados:
            return None
        return encontrados

    def anular_dispensacion(self, numero):
        dispensacion = None
        for d in self.dispensaciones:
            if d.numero == numero:
                dispensacion = d

        if dispensacion is None:
            return "Error: no existe una dispensación con ese número"
        if dispensacion.estado != "activa":
            return "Error: la dispensación ya está anulada"

        medicamento = None
        for m in self.medicamentos:
            if m.codigo == dispensacion.codigo:
                medicamento = m

        if medicamento is None:
            return "Error: no existe el medicamento de esta dispensación"

        medicamento.unidades += dispensacion.cantidad
        dispensacion.estado = "anulada"
        self.guardar()
        self.guardar_dispensaciones()
        return f"Dispensación {numero} anulada. Se devolvieron {dispensacion.cantidad} unidades"

    def mostrar_dispensaciones(self):
        if not self.dispensaciones:
            return None
        return self.dispensaciones

    def reporte_general(self):
        total_medicamentos = len(self.medicamentos)
        total_unidades = 0
        valor_inventario = 0
        for m in self.medicamentos:
            total_unidades += m.unidades
            valor_inventario += m.precio * m.unidades

        activas = 0
        anuladas = 0
        total_recaudado = 0
        for d in self.dispensaciones:
            if d.estado == "activa":
                activas += 1
                total_recaudado += d.total
            else:
                anuladas += 1

        return total_medicamentos, total_unidades, valor_inventario, activas, anuladas, total_recaudado
