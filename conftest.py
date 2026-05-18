# conftest.py
# Este archivo es especial para Pytest.
# Acá configuramos el navegador antes de que corran los tests.
# Pytest lo detecta automáticamente, no hace falta importarlo en ningún otro archivo.

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


# @pytest.fixture es una "marca" que le dice a Pytest:
# "esta función prepara algo que los tests van a necesitar".
# Cuando un test pide "driver" como parámetro, Pytest llama a esta función.
@pytest.fixture
def driver():

    # Configuramos opciones básicas para el navegador Chrome
    opciones = Options()
    opciones.add_argument("--start-maximized")        # Abre Chrome en pantalla completa
    opciones.add_argument("--no-sandbox")             # Necesario en Linux
    opciones.add_argument("--disable-dev-shm-usage")  # Evita problemas de memoria en Linux

    # Para correr sin ventana (útil en servidores), descomentá esta línea:
    # opciones.add_argument("--headless")

    # Abrimos el navegador Chrome con las opciones de arriba
    # Selenium 4 encuentra el chromedriver solo, no hace falta indicar la ruta
    navegador = webdriver.Chrome(options=opciones)

    # Espera implícita: si un elemento no aparece de inmediato,
    # Selenium va a esperar hasta 10 segundos antes de dar error.
    navegador.implicitly_wait(10)

    # "yield" le entrega el navegador al test que lo pidió.
    # Todo lo que está DESPUÉS del yield se ejecuta cuando el test termina.
    yield navegador

    # Cuando el test termina (pase o falle), cerramos el navegador
    print("\nCerrando el navegador...")
    navegador.quit()
