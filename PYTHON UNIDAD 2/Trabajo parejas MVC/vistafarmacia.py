import os
from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow, QMessageBox, QTableWidgetItem


class Vista_Farmacia(QMainWindow):
    def __init__(self):
        super().__init__()
        ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vista.ui")
        uic.loadUi(ruta, self)

    def solicitar_medicamento(self, validar_nombre, validar_precio, validar_unidades):
        nombre = self.txt_nombre.text().strip()
        error = validar_nombre(nombre)
        if error:
            self.error(error)
            return None

        try:
            precio = float(self.txt_precio.text())
        except ValueError:
            self.error("El precio debe ser un número")
            return None
        error = validar_precio(precio)
        if error:
            self.error(error)
            return None

        try:
            unidades = int(self.txt_cantidad.text())
        except ValueError:
            self.error("La cantidad debe ser un número entero")
            return None
        error = validar_unidades(unidades)
        if error:
            self.error(error)
            return None

        controlado = "si" if self.rb_si.isChecked() else "no"
        return nombre, precio, unidades, controlado

    def solicitar_dispensacion(self):
        try:
            codigo = int(self.txt_codigo.text())
            cantidad = int(self.txt_cantidad_Dispensar.text())
        except ValueError:
            self.error("Código y cantidad deben ser números enteros")
            return None
        return codigo, cantidad

    def solicitar_nombre(self):
        return self.txt_nombre.text().strip()

    def solicitar_numero_dispensacion(self):
        fila = self.tbl_dispensar.currentRow()
        if fila < 0:
            self.error("Seleccione una dispensación en la tabla")
            return None
        return int(self.tbl_dispensar.item(fila, 0).text())

    def llenar_tabla(self, tabla, filas):
        tabla.setRowCount(len(filas))
        for i, fila in enumerate(filas):
            for j, valor in enumerate(fila):
                tabla.setItem(i, j, QTableWidgetItem(str(valor)))

    def mostrar_medicamentos(self, medicamentos):
        filas = [(m.codigo, m.nombre, f"{m.precio:.2f}", m.unidades, m.controlado)
                 for m in medicamentos]
        self.llenar_tabla(self.tbl_medicamentos, filas)

    def mostrar_dispensaciones(self, dispensaciones):
        filas = [(d.numero, d.codigo, d.cantidad, f"{d.total:.2f}", d.fecha, d.estado)
                 for d in dispensaciones]
        self.llenar_tabla(self.tbl_dispensar, filas)

    def mostrar_reporte(self, reporte):
        medicamentos, unidades, valor, activas, anuladas, recaudado = reporte
        QMessageBox.information(self, "Reporte general",
            f"Medicamentos registrados: {medicamentos}\n"
            f"Unidades en inventario: {unidades}\n"
            f"Valor del inventario: ${valor:.2f}\n"
            f"Dispensaciones activas: {activas}\n"
            f"Dispensaciones anuladas: {anuladas}\n"
            f"Total recaudado (solo activas): ${recaudado:.2f}")

    def mostrar_mensaje(self, mensaje):
        QMessageBox.information(self, "Farmacia", str(mensaje))

    def error(self, mensaje):
        QMessageBox.warning(self, "Error", str(mensaje))

    def mostrar_invalido(self):
        self.error("Dato inválido")

    def limpiar(self):
        for campo in (self.txt_nombre, self.txt_precio, self.txt_cantidad,
                      self.txt_codigo, self.txt_cantidad_Dispensar):
            campo.clear()