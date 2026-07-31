import re
import time
import random
from playwright.sync_api import Page, expect, Playwright, sync_playwright
from funciones import Funciones_Globales

# playwright codegen https://www.saucedemo.com/

# Variables globales
tiempo=1.5
ruta="Imagenes/upload/"
pdf1="C:/Users/carlo/Downloads/Certificado.pdf"


def test_uploadFiles(playwright: Playwright) -> None:
    browser=playwright.chromium.launch(headless=False, slow_mo=tiempo)
    #context=browser.new_context(record_video_dir="Videos/Checkbox3")
    context=browser.new_context(
        viewport={'width':1500, 'height':800},
        #record_video_dir = "Videos/Checkbox"

    )
    
    # Inicia Tracy Viewer
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    
    page = context.new_page()
    page.goto("https://www.saucedemo.com")
     
    page.set_default_timeout(5000)
    
    # Variable agregar sting random
    # numA2=random.sample(range(1,100000),6)
    
    # Creando nuestro Objeto de tipo funciones Globales
    F=Funciones_Globales(page)
    
    F.Validar_titulo_pagina("Swag Labs")

    # Validar URL
    F.Validar_url("https://www.saucedemo.com",tiempo)
    
    F.Scroll_xy(0,400)
    F.Esperar(tiempo)

    F.Click("[data-test=\"username\"]",1)
    F.Texto("[data-test=\"username\"]","standard_user",3)
    F.Click("[data-test=\"password\"]",1)
    F.Texto("[data-test=\"password\"]","secret_sauce",3)
    F.Click("[data-test=\"login-button\"]",1)
    page.get_by_role("button", name="Open Menu").click()
