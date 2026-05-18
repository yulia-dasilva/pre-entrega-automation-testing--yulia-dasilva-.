# Pre-Entrega — Automatización QA con Selenium

**Curso:** Automation Testing — Talento Tech  
**Sitio testeado:** https://www.saucedemo.com

---

## ¿Para qué sirve este proyecto?

Este proyecto automatiza pruebas sobre el sitio SauceDemo usando Python, Selenium y Pytest.

En lugar de abrir el navegador a mano y hacer clic nosotros, el script lo hace automáticamente y verifica que todo funcione bien.

Las pruebas que automatizamos son:
- Que el login con credenciales válidas funciona
- Que la página de inventario muestra el título "Products"
- Que hay productos cargados en la página
- Que el menú, el carrito y el filtro están visibles
- Que se puede agregar un producto al carrito
- Que el producto aparece dentro del carrito

---

## Tecnologías que usamos

| Python | Lenguaje con el que escribimos el código |
| Selenium | Controla el navegador Chrome automáticamente |
| Pytest | Ejecuta las pruebas y muestra los resultados |
| pytest-html | Genera un reporte en HTML con los resultados |
| Git | Guarda el historial de cambios del proyecto |
| GitHub | Sube el proyecto a internet para compartirlo |


**¿Qué hace cada archivo importante?**

- `test_saucedemo.py` — tiene las 6 pruebas. Cada función `test_` es una prueba independiente.
- `helpers.py` — tiene funciones que usamos en varios tests, como `hacer_login()`. Las ponemos acá para no repetir el mismo código en cada prueba.
- `conftest.py` — abre Chrome antes de cada test y lo cierra cuando termina.
- `credenciales.json` — guarda los datos de prueba en un archivo separado.

---

## Cómo instalar el proyecto

### Paso 1: Tener Python instalado

Verificá que tenés Python instalado escribiendo esto en la terminal:
```
python --version
```
Tiene que mostrar algo como `Python 3.10.x` o superior.

### Paso 2: Tener Google Chrome instalado

El proyecto abre Chrome automáticamente, así que Chrome tiene que estar instalado.

### Paso 3: Crear un entorno virtual

Un entorno virtual es una carpeta aislada donde instalamos las librerías del proyecto sin mezclarlas con el resto de Python.

```
python -m venv venv
```

Activarlo en Windows:
```
venv\Scripts\activate
```

Activarlo en Mac o Linux:
```
source venv/bin/activate
```

Cuando está activo, vas a ver `(venv)` al principio de la línea en la terminal.

### Paso 4: Instalar las librerías

```
pip install -r requirements.txt
```

Esto instala Selenium, Pytest y pytest-html de una sola vez.

---

## Cómo ejecutar las pruebas

Asegurate de estar en la carpeta del proyecto y de tener el entorno virtual activo.

**Ejecutar todos los tests y generar reporte HTML:**
```
pytest tests/test_saucedemo.py -v --html=reports/reporte.html
```

**Ejecutar todos los tests sin reporte:**
```
pytest tests/test_saucedemo.py -v
```

**Ejecutar un solo test:**
```
pytest tests/test_saucedemo.py::test_login_exitoso -v
```

**Ver los mensajes que imprimimos con print():**
```
pytest tests/test_saucedemo.py -v -s
```

**Ver el reporte HTML:** después de ejecutar con `--html`, abrí el archivo `reports/reporte.html` en el navegador.

---

## Las 6 pruebas del proyecto

| Prueba | Qué verifica |
|---|---|
| `test_login_exitoso` | Que la URL cambia a `/inventory.html` después del login |
| `test_titulo_inventario` | Que el título de la sección dice "Products" |
| `test_productos_visibles` | Que hay al menos 1 producto + nombre y precio del primero |
| `test_elementos_interfaz` | Que el menú, el carrito y el filtro están visibles |
| `test_agregar_producto_carrito` | Que el contador del carrito muestra "1" al agregar un producto |
| `test_producto_en_carrito` | Que el producto agregado aparece en la página del carrito |

---



