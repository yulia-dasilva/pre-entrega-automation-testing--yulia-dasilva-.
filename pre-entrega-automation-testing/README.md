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

| Tecnología | Para qué la usamos |
|---|---|
| Python | Lenguaje con el que escribimos el código |
| Selenium | Controla el navegador Chrome automáticamente |
| Pytest | Ejecuta las pruebas y muestra los resultados |
| pytest-html | Genera un reporte en HTML con los resultados |
| Git | Guarda el historial de cambios del proyecto |
| GitHub | Sube el proyecto a internet para compartirlo |

---

## Estructura del proyecto

```
pre-entrega-automation-testing-[nombre-apellido]/
│
├── tests/
│   ├── __init__.py
│   └── test_saucedemo.py     <- acá están las 6 pruebas
│
├── utils/
│   ├── __init__.py
│   └── helpers.py            <- funciones reutilizables (login, obtener productos)
│
├── datos/
│   └── credenciales.json     <- datos de prueba guardados en JSON
│
├── reports/                  <- acá se guarda el reporte HTML cuando lo generamos
│
├── conftest.py               <- configura y abre el navegador antes de cada test
├── pytest.ini                <- configuración de Pytest
├── requirements.txt          <- lista de librerías que hay que instalar
├── .gitignore                <- le dice a Git qué archivos ignorar
└── README.md                 <- este archivo
```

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

## Cómo subir el proyecto a GitHub

### Primera vez (configurar Git y subir)

```bash
# Pararse dentro de la carpeta del proyecto
cd pre-entrega-automation-testing-nombre-apellido

# Iniciar Git en el proyecto
git init

# Agregar todos los archivos
git add .

# Hacer el primer commit (guardar los cambios con un mensaje)
git commit -m "Primer commit - proyecto de pre-entrega creado"
```

Después en GitHub:
1. Crear un repositorio nuevo (vacío, sin README)
2. Copiar la URL que da GitHub (algo como `https://github.com/tu-usuario/nombre-repo.git`)
3. Conectar y subir:

```bash
git remote add origin https://github.com/TU-USUARIO/pre-entrega-automation-testing-nombre-apellido.git
git branch -M main
git push -u origin main
```

### Cada vez que modificás algo

```bash
# Ver qué archivos cambiaron
git status

# Agregar los cambios
git add .

# Guardar con un mensaje que describe qué cambiaste
git commit -m "Agrego test de login con verificación de URL"

# Subir a GitHub
git push
```

### Ejemplos de mensajes de commit

```
git commit -m "Estructura inicial del proyecto creada"
git commit -m "Agrego test de login exitoso"
git commit -m "Agrego funciones de ayuda en helpers.py"
git commit -m "Agrego test del carrito con espera explícita"
git commit -m "Completo README con instrucciones"
```

---

## Qué puntos de la consigna cumple este proyecto

- Lenguaje: Python
- Framework de testing: Pytest
- Automatización web: Selenium WebDriver
- Control de versiones: Git y GitHub
- Al menos 2 archivos separados: `test_saucedemo.py` y `helpers.py`
- Comentarios en el código explicando qué hace cada parte
- Caso de prueba de login con validación de redirección
- Caso de prueba de navegación con verificación de título y productos
- Caso de prueba del carrito: agregar producto, verificar contador, entrar al carrito
- Estructura de carpetas: `tests/`, `utils/`, `datos/`, `reports/`
- README con propósito, tecnologías, instalación y comandos de ejecución
- Comando para generar reporte: `pytest tests/test_saucedemo.py -v --html=reports/reporte.html`

---

## Problemas frecuentes

**No encuentra chromedriver**  
Selenium 4 lo descarga solo. Si hay error, verificá que Chrome esté instalado.

**No encuentra el módulo selenium**  
Activá el entorno virtual antes de ejecutar: `source venv/bin/activate` (Mac/Linux) o `venv\Scripts\activate` (Windows).

**Los tests tardan mucho o fallan por timeout**  
Puede ser que la conexión a internet esté lenta. Podés aumentar el tiempo de espera en `conftest.py` cambiando `implicitly_wait(10)` a `implicitly_wait(15)`.

