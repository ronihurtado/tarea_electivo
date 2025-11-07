# Tarea 2 - Métodos Numéricos (Electivo II)

**Autor:** Valeria Fernandez, Joseph Damian, Ronield Sanchez
**Asignatura:** Electivo II – Métodos numéricos

## Descripción

Este proyecto implementa, en **Python (POO)**, distintos métodos para encontrar raíces de ecuaciones no lineales.
El código está diseñado para ser claro, modular y fácil de ejecutar desde cualquier entorno.

## Métodos incluidos

### Métodos de bracketing

* **Bisección**
* **Falsa Posición (Regula Falsi)**

### Métodos abiertos

* **Punto Fijo**
* **Newton-Raphson**
* **Secante**
* **Brent**

## Estructura del proyecto

```
tarea_electivo/
├─ src/
│  └─ root_finding.py         # Implementación de los métodos (POO)
├─ demo/
│  ├─ demo_bisection.py
│  ├─ demo_false_position.py
│  ├─ demo_fixed_point.py
│  ├─ demo_newton.py
│  ├─ demo_secant.py
│  ├─ demo_brent.py
│  └─ run_all.py             
├─ requirements.txt
└─ README.md
```

---

## Instalación

1. Clonar el repositorio o descargar el ZIP:

   ```bash
   git clone https://github.com/ronihurtado/tarea_electivo.git
   cd tarea_electivo
   ```

2. (Opcional) Crear un entorno virtual:

   ```bash
   python -m venv venv
   venv\Scripts\activate    # Windows


3. Instalar dependencias:

   ```bash
   python -m pip install -r requirements.txt


## Ejecución de la demo

Para ejecutar **todas las demostraciones**:

```bash
python -m demo.run_all
```

O para probar cada método individualmente:

```bash
python -m demo.demo_bisection
python -m demo.demo_false_position
python -m demo.demo_fixed_point
python -m demo.demo_newton
python -m demo.demo_secant
python -m demo.demo_brent
```

> Nota: si prefieres ejecutar con `python demo/run_all.py` en Windows, añade al inicio de cada demo y `run_all.py` estas líneas para que Python encuentre `src`:
>
> ```python
> import os, sys
> sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
> ```


## Nota sobre uso de LLMs

Parte del código y documentación fue redactado con asistencia de **ChatGPT y Github Copilot**, siguiendo las especificaciones del enunciado.
La implementación, validación y pruebas fueron realizadas por **Valeria Fernandez, Ronield Sanchez, Joseph Damian**.

