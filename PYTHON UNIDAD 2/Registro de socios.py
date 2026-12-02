
# Plantilla base · PyQt6 · POO II · TEC Azuay
# Copie este archivo para los retos o para un ejercicio nuevo.

import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel,
    QLineEdit, QTextEdit, QComboBox, QCheckBox,
    QRadioButton, QPushButton, QTableWidget,
    QTableWidgetItem, QMessageBox,
    QVBoxLayout, QHBoxLayout, QFormLayout
)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("Cooperativa - Registro de Socios")
ventana.resize(750, 650)
contenedor = QWidget()
columna = QVBoxLayout()


lbl_titulo = QLabel("REGISTRO DE SOCIOS")
columna.addWidget(lbl_titulo)

formulario = QFormLayout()
lgenero = QHBoxLayout()
lHorizontal = QHBoxLayout()

txt_cedula = QLineEdit()
txt_nombre = QLineEdit()
txt_direccion = QTextEdit()
txt_direccion.setFixedHeight(70)

cbx_tipo_cuenta = QComboBox()
cbx_tipo_cuenta.addItems(["Seleccione el tipo", "Ahorros", "Corriente"])

rb_masculino = QRadioButton("Masculino")
rb_femenino = QRadioButton("Femenino")
lgenero.addWidget(rb_masculino)
lgenero.addWidget(rb_femenino)

chebx_terminos = QCheckBox("Acepto los términos y condiciones")

btn_guardar = QPushButton("Guardar socio")
btn_limpiar = QPushButton("Limpiar formulario")
lHorizontal.addWidget(btn_guardar)
lHorizontal.addWidget(btn_limpiar)

tabla = QTableWidget(0, 5)
tabla.setHorizontalHeaderLabels([
    "Cédula", "Nombre", "Tipo de cuenta", "Género", "Dirección"
])


def guardar_socio():
    cedula = txt_cedula.text()
    nombre = txt_nombre.text()
    direccion = txt_direccion.toPlainText()
    tipo_cuenta = cbx_tipo_cuenta.currentText()

    genero = ""
    if rb_masculino.isChecked():
        genero = "Masculino"
    elif rb_femenino.isChecked():
        genero = "Femenino"

    fila = tabla.rowCount()
    tabla.insertRow(fila)
    tabla.setItem(fila, 0, QTableWidgetItem(cedula))
    tabla.setItem(fila, 1, QTableWidgetItem(nombre))
    tabla.setItem(fila, 2, QTableWidgetItem(tipo_cuenta))
    tabla.setItem(fila, 3, QTableWidgetItem(genero))
    tabla.setItem(fila, 4, QTableWidgetItem(direccion))

    QMessageBox.information(ventana, "Guardado", "Socio guardado correctamente")


def limpiar():
    txt_cedula.clear()
    txt_nombre.clear()
    txt_direccion.clear()
    cbx_tipo_cuenta.setCurrentIndex(0)
    rb_masculino.setChecked(False)
    rb_femenino.setChecked(False)
    chebx_terminos.setChecked(False)
    QMessageBox.warning(ventana, "Limpiar: ", "Formulario limpiado")

btn_guardar.clicked.connect(guardar_socio)
btn_limpiar.clicked.connect(limpiar)

formulario.addRow(QLabel("Cédula:"), txt_cedula)
formulario.addRow(QLabel("Nombre:"), txt_nombre)
formulario.addRow(QLabel("Dirección:"), txt_direccion)
formulario.addRow(QLabel("Tipo de cuenta:"), cbx_tipo_cuenta)
formulario.addRow(QLabel("Género:"), lgenero)

columna.addLayout(formulario)
columna.addWidget(chebx_terminos)
columna.addLayout(lHorizontal)
columna.addWidget(tabla)


contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())
