# Farmacia del Barrio - Caso [N°3]

Proyecto de escritorio en Python con PyQt6 para llevar el inventario y las dispensaciones de una farmacia usando el patrón MVC.

## ¿Qué hizo cada uno?

* **David Ortega:** Diseño de la interfaz en Qt Designer (`vista.ui`), carga de la vista (`vistafarmacia.py`), pruebas de validación y documentación.
* **Joseph Minchala:** Lógica del negocio y manejo de archivos (`modelofarmacia.py`), conexión de eventos en el controlador (`controladorfarmacia.py`) y pruebas generales.

## Requisitos y ejecución

Necesitas tener instalado **Python 3.10+** y **PyQt6**:

```bash
pip install PyQt6

Para correr el programa, abre la terminal dentro de la carpeta del proyecto y ejecuta:

```bash
python main.py
```

Si `medicamentos.txt` no existe todavía, el programa lo crea solo con 3 medicamentos de prueba.

## Qué hace el sistema

* **Agregar:** registra medicamentos con nombre, precio, unidades y si es controlado (`SI`/`NO`).
* **Buscar:** filtra medicamentos por nombre (si lo dejas vacío muestra todos).
* **Dispensar:** descuenta unidades del inventario usando el código del medicamento.
* **Anular:** cancela una dispensación seleccionada en la tabla y devuelve las unidades al stock.
* **Reporte general:** muestra el resumen del inventario, dispensaciones activas/anuladas y el total recaudado.

### Validaciones incluidas

* No deja guardar nombres vacíos, repetidos o con comas.
* El precio y las unidades deben ser mayores a 0.
* No deja dispensar más unidades de las que hay en stock.
* Si el medicamento es controlado, solo deja dispensar máximo 2 unidades por vez.
* No se puede anular una dispensación que ya estaba anulada.

## Estructura de archivos

```text
Trabajo parejas MVC/
├── main.py                 # Arranca la app
├── modelofarmacia.py       # Lógica y lectura/escritura de los .txt
├── vistafarmacia.py        # Carga la ventana desde vista.ui
├── controladorfarmacia.py  # Conecta los botones con el modelo
├── vista.ui                # Interfaz hecha en Qt Designer
├── medicamentos.txt        # Archivo de inventario
├── dispensaciones.txt      # Archivo de ventas/dispensaciones
└── Recursos/
    └── images.jpg
```

## Capturas de pruebas

**1. Registro y validaciones**
![Registro](capturas/registro.png)

**2. Dispensación de medicamentos**
![Dispensacion](capturas/dispensacion.png)

**3. Anulación de dispensación**
![Anulacion](capturas/anulacion.png)

**4. Reporte general**
![Reporte](capturas/reporte.png)