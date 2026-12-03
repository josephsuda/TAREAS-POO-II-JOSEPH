import os
import sys
from PyQt6.QtWidgets import QApplication
from modelofarmacia import Farmacia
from controladorfarmacia import Controlador_farmacia
from vistafarmacia import Vista_Farmacia

os.chdir(os.path.dirname(os.path.abspath(__file__)))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    modelo = Farmacia()
    vista = Vista_Farmacia()
    controlador = Controlador_farmacia(modelo, vista)
    controlador.ejecutar()
    app.aboutToQuit.connect(modelo.guardar)
    vista.show()
    sys.exit(app.exec())