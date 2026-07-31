import re
import time
import random
from playwright.sync_api import Page, expect, Playwright, sync_playwright
from funciones import Funciones_Globales


# Variables globales
tiempo=1.5
ruta="Imagenes/lista_dinamica/"
# pdf1="C:/Users/carlo/Downloads/Certificado.pdf"


def test_lista_dinamica(playwright: Playwright) -> None:
    browser=playwright.chromium.launch(headless=False, slow_mo=tiempo)
    # headless=False --> Mostrar en tiempo real lo que hace el programa
    # slow_mo=tiempo --> Añade una pauda designada entre cada acción
    
    #context=browser.new_context(record_video_dir="Videos/Checkbox3")
    context=browser.new_context(
        viewport={'width':1500, 'height':800},
        #record_video_dir = "Videos/Checkbox"

    )
    page = context.new_page()
    page.goto("https://www.google.com/")
     
    page.set_default_timeout(5000)
    page.mouse.wheel(0,400)
    time.sleep(1)
    
    # Creando nuestro Objeto de tipo funciones Globales
    F=Funciones_Globales(page)
    F.Validar_titulo_pagina("Google")
    F.Scroll_xy(0,400)
    
    F.Validar_url("https://www.google.com/") 
    F.Texto("(//textarea[@id='APjFqb'])[1]","Ferra",2) 
    F.Click("(//span[normalize-space()='Ferran Torres'])[1]",1)  
    F.Esperar(5)
    F.Tab(3)

    
    context.close()
    browser.close()