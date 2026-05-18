# utils/helpers.py
# Este archivo tiene funciones de ayuda que usamos en los tests.
# La idea es no repetir el mismo código en cada prueba.
# Por ejemplo: el login lo necesitamos en casi todos los tests,
# entonces lo escribimos una sola vez acá y lo llamamos desde los tests.

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# Guardamos la URL y las credenciales en variables para no escribirlas cada vez
URL_LOGIN = "https://www.saucedemo.com"
USUARIO = "standard_user"
PASSWORD = "secret_sauce"


def hacer_login(navegador, usuario, password):
    # Esta función abre la página de login y completa el formulario.
    # La usamos al principio de cada test porque casi siempre necesitamos estar logueados.

    # Abrimos la página de SauceDemo
    navegador.get(URL_LOGIN)

    # Esperamos a que el campo de usuario aparezca en la pantalla
    # WebDriverWait espera hasta 10 segundos. Si no aparece, da error.
    espera = WebDriverWait(navegador, 10)
    espera.until(EC.visibility_of_element_located((By.ID, "user-name")))

    # Escribimos el usuario en el campo con id="user-name"
    navegador.find_element(By.ID, "user-name").send_keys(usuario)

    # Escribimos la contraseña en el campo con id="password"
    navegador.find_element(By.ID, "password").send_keys(password)

    # Hacemos clic en el botón de login con id="login-button"
    navegador.find_element(By.ID, "login-button").click()

    print("Login realizado con usuario: " + usuario)


def obtener_productos(navegador):
    # Esta función devuelve la lista de todos los productos que se ven en la página.
    # find_elements (con S al final) devuelve una lista, no un solo elemento.

    lista_productos = navegador.find_elements(By.CLASS_NAME, "inventory_item")

    print("Cantidad de productos encontrados: " + str(len(lista_productos)))

    return lista_productos
