import re
import time
import random
from playwright.sync_api import Page, expect, Playwright, sync_playwright
from funciones import Funciones_Globales


# Variables globales
tiempo=1.5
ruta="Imagenes/calendarios/"


def test_calendarios(playwright: Playwright) -> None:
    browser=playwright.chromium.launch(headless=False, slow_mo=tiempo)
    #context=browser.new_context(record_video_dir="Videos/Checkbox3")
    context=browser.new_context(
        viewport={'width':1500, 'height':800},
        #record_video_dir = "Videos/Checkbox"

    )
    page = context.new_page()
    page.goto("http://127.0.0.1:5500/Playwright/Ejemplos/calendario.html")
    
     
    page.set_default_timeout(5000)
    
    # Variable agregar sting random
    numA2=random.sample(range(1,100000),6)
    
    # Creando nuestro Objeto de tipo funciones Globales
    F=Funciones_Globales(page)
    
    F.Validar_titulo_pagina("Calendario Pruebas QA")

    # Validar URL
    F.Validar_url("http://127.0.0.1:5500/Playwright/Ejemplos/calendario.html",tiempo)
    
    
    # Nombre Correo Número

    F.Texto("(//input[@placeholder='First name'])[1]","Sergio",tiempo)
    F.Texto("(//input[@placeholder='Last name'])[1]","Espinoza",tiempo)
    F.Texto("(//input[@placeholder='Number'])[1]","9964"+str(numA2[0]),tiempo)
    F.Texto("(//input[@id='exampleFormControlInput1'])[1]","correo"+str(numA2[0])+".com",tiempo)
    F.Texto("(//textarea[@id='exampleFormControlTextarea1'])[1]","Texto de prueba",tiempo)

    # Checkbox
    F.Scroll_xy(0,500)
    F.Click("(//input[@id='defaultCheck1'])[1]",tiempo)
    
    # Calendarios
    
    # Para selector
    #F.Texto("(//input[@placeholder='Select date'])[1]","7/17/2026",tiempo)
    
    # Para tabla 
    F.Click("(//input[@placeholder='Select date'])[1]",tiempo)
    F.Click("(//div[contains(text(),'19')])[1]",tiempo)
    
    # Calendarios 2
    
    F.Texto("(//input[@placeholder='Select date'])[2]","7/25/2026",tiempo)
    
    # Hacer click en otra area
    #F.Mouse_xy(0,50)
    
    # Función tab
    F.Tab(3)
    
    F.Esperar(3)
        
    # Submit
    F.Click("(//button[normalize-space()='Submit'])[1]",tiempo)
    
        
    
    F.Esperar(2)
    
    context.close()
    browser.close()