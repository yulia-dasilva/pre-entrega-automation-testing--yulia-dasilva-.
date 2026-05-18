# tests/test_saucedemo.py
# Este es el archivo principal con todas las pruebas automatizadas.
# Cada función que empiece con "test_" es una prueba que Pytest va a ejecutar.
#
# Pruebas que hacemos:
#   1. test_login_exitoso          - verifica que el login funciona
#   2. test_titulo_inventario      - verifica que el título diga "Products"
#   3. test_productos_visibles     - verifica que haya productos en la página
#   4. test_elementos_interfaz     - verifica que el menú, carrito y filtro estén presentes
#   5. test_agregar_producto_carrito - agrega un producto y verifica el contador del carrito
#   6. test_producto_en_carrito    - verifica que el producto esté dentro del carrito

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Importamos las funciones y variables que creamos en helpers.py
from utils.helpers import hacer_login, obtener_productos, USUARIO, PASSWORD


# --------------------------------------------------
# TEST 1: Login exitoso
# --------------------------------------------------
def test_login_exitoso(driver):
    # Verificamos que después de hacer login, la URL cambia a /inventory.html

    print("TEST 1: Verificando login exitoso")

    # Llamamos a la función de login que creamos en helpers.py
    hacer_login(driver, USUARIO, PASSWORD)

    # Verificamos que la URL actual contiene "/inventory.html"
    # Si esto no se cumple, el test falla y muestra el mensaje de error
    assert "/inventory.html" in driver.current_url, "Error: no redirigió al inventario"

    print("URL actual: " + driver.current_url)
    print("TEST OK - Login exitoso")


# --------------------------------------------------
# TEST 2: Título de la página de inventario
# --------------------------------------------------
def test_titulo_inventario(driver):
    # Verificamos que el título de la sección de productos diga "Products"

    print("TEST 2: Verificando título de la página de inventario")

    # Primero hacemos login
    hacer_login(driver, USUARIO, PASSWORD)

    # Esperamos a que el título sea visible en la pantalla
    # WebDriverWait espera hasta 10 segundos antes de dar error
    espera = WebDriverWait(driver, 10)
    espera.until(EC.visibility_of_element_located((By.CLASS_NAME, "title")))

    # Buscamos el elemento que tiene el título y leemos su texto con .text
    titulo = driver.find_element(By.CLASS_NAME, "title").text

    print("Título encontrado: " + titulo)

    # Verificamos que el texto sea exactamente "Products"
    assert titulo == "Products", "Error: el título no es 'Products', es: " + titulo

    print("TEST OK - Título correcto")


# --------------------------------------------------
# TEST 3: Productos visibles en la página
# --------------------------------------------------
def test_productos_visibles(driver):
    # Verificamos que hay productos cargados en la página de inventario
    # También mostramos el nombre y precio del primer producto

    print("TEST 3: Verificando que hay productos visibles")

    # Hacemos login
    hacer_login(driver, USUARIO, PASSWORD)

    # Llamamos a la función que busca todos los productos
    productos = obtener_productos(driver)

    # Verificamos que la lista no esté vacía (que haya al menos 1 producto)
    assert len(productos) > 0, "Error: no se encontraron productos en la página"

    # Mostramos el nombre y precio del primer producto
    # find_element (sin S) busca el primero que coincida
    nombre = driver.find_element(By.CLASS_NAME, "inventory_item_name").text
    precio = driver.find_element(By.CLASS_NAME, "inventory_item_price").text

    print("Primer producto: " + nombre)
    print("Precio: " + precio)
    print("TEST OK - Se encontraron " + str(len(productos)) + " productos")


# --------------------------------------------------
# TEST 4: Elementos importantes de la interfaz
# --------------------------------------------------
def test_elementos_interfaz(driver):
    # Verificamos que los elementos principales de la pantalla estén presentes:
    # el menú hamburguesa, el ícono del carrito y el filtro de productos

    print("TEST 4: Verificando elementos de la interfaz")

    # Hacemos login
    hacer_login(driver, USUARIO, PASSWORD)

    # Buscamos el botón de menú (las tres rayitas arriba a la izquierda)
    # By.ID busca por el atributo id del elemento HTML
    menu = driver.find_element(By.ID, "react-burger-menu-btn")
    assert menu.is_displayed(), "Error: el menú no está visible"
    print("Menú hamburguesa: visible")

    # Buscamos el ícono del carrito
    # By.CLASS_NAME busca por la clase CSS del elemento
    carrito = driver.find_element(By.CLASS_NAME, "shopping_cart_link")
    assert carrito.is_displayed(), "Error: el ícono del carrito no está visible"
    print("Ícono del carrito: visible")

    # Buscamos el filtro/selector de orden de productos
    filtro = driver.find_element(By.CLASS_NAME, "product_sort_container")
    assert filtro.is_displayed(), "Error: el filtro de productos no está visible"
    print("Filtro de productos: visible")

    print("TEST OK - Todos los elementos de la interfaz están presentes")


# --------------------------------------------------
# TEST 5: Agregar producto al carrito
# --------------------------------------------------
def test_agregar_producto_carrito(driver):
    # Verificamos que al hacer clic en "Add to cart", el contador del carrito muestra 1

    print("TEST 5: Verificando que se puede agregar un producto al carrito")

    # Hacemos login
    hacer_login(driver, USUARIO, PASSWORD)

    # Esperamos a que los productos estén cargados antes de hacer clic
    espera = WebDriverWait(driver, 10)
    espera.until(EC.visibility_of_element_located((By.CLASS_NAME, "inventory_item")))

    # Hacemos clic en el botón "Add to cart" del primer producto
    # By.CSS_SELECTOR busca el primer botón cuyo id empieza con "add-to-cart"
    boton_agregar = driver.find_element(By.CSS_SELECTOR, "button[id^='add-to-cart']")
    boton_agregar.click()

    print("Clic en Add to cart realizado")

    # Esperamos a que aparezca el número (badge) encima del carrito
    # Usamos espera explícita porque puede tardar un momento en aparecer
    espera.until(EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge")))

    # Leemos el número que muestra el carrito
    contador = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text

    print("Contador del carrito: " + contador)

    # Verificamos que el contador dice "1"
    assert contador == "1", "Error: el contador del carrito debería ser 1, pero es: " + contador

    print("TEST OK - Producto agregado y contador verificado")


# --------------------------------------------------
# TEST 6: Producto visible dentro del carrito
# --------------------------------------------------
def test_producto_en_carrito(driver):
    # Verificamos que después de agregar un producto y entrar al carrito,
    # el producto efectivamente aparece en la lista del carrito

    print("TEST 6: Verificando que el producto aparece dentro del carrito")

    # Hacemos login
    hacer_login(driver, USUARIO, PASSWORD)

    # Esperamos que los productos estén cargados
    espera = WebDriverWait(driver, 10)
    espera.until(EC.visibility_of_element_located((By.CLASS_NAME, "inventory_item")))

    # Guardamos el nombre del primer producto para compararlo después en el carrito
    nombre_producto = driver.find_element(By.CLASS_NAME, "inventory_item_name").text
    print("Producto a agregar: " + nombre_producto)

    # Hacemos clic en el botón "Add to cart" del primer producto
    boton_agregar = driver.find_element(By.CSS_SELECTOR, "button[id^='add-to-cart']")
    boton_agregar.click()

    # Esperamos a que aparezca el badge del carrito
    espera.until(EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge")))

    # Hacemos clic en el ícono del carrito para ir a la página del carrito
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    print("Navegando al carrito...")

    # Esperamos a que la página del carrito cargue y muestre el producto
    espera.until(EC.visibility_of_element_located((By.CLASS_NAME, "cart_item")))

    # Leemos el nombre del producto que aparece en el carrito
    nombre_en_carrito = driver.find_element(By.CLASS_NAME, "inventory_item_name").text
    print("Producto en carrito: " + nombre_en_carrito)

    # Verificamos que el nombre coincide con el que agregamos
    assert nombre_en_carrito == nombre_producto, "Error: el producto en el carrito no coincide"

    # Verificamos que estamos en la página del carrito
    assert "/cart.html" in driver.current_url, "Error: no estamos en la página del carrito"

    print("URL del carrito: " + driver.current_url)
    print("TEST OK - Producto verificado dentro del carrito")

