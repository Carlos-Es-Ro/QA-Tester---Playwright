import re
import time
from playwright.sync_api import Page, expect, Playwright, sync_playwright
from funciones import Funciones_Globales


# Variables globales
tiempo=0.3
ruta="Imagenes/select1/"

def test_select1(playwright: Playwright) -> None:
    browser=playwright.chromium.launch(headless=False, slow_mo=tiempo)
    #context=browser.new_context(record_video_dir="Videos/Checkbox3")
    context=browser.new_context(
        viewport={'width':1500, 'height':800},
        #record_video_dir = "Videos/Checkbox"

    )
    page = context.new_page()
    page.goto("https://rodrigovillanueva.com.mx/laboratorio/modulo2_formularios.html")
    
     
    page.set_default_timeout(5000)
    
    # Creando nuestro Objeto de tipo funciones Globales
    F=Funciones_Globales(page)
    
    F.Validar_titulo_pagina("Módulo 2 - Formularios Avanzados")

    # Validar URL
    F.Validar_url("https://rodrigovillanueva.com.mx/laboratorio/modulo2_formularios.html",tiempo)
    
    #F.Scroll_xy(0,800,1)
    #F.Esperar(10)
    
    # Nombre

    F.Texto_img("//input[@id='nombre']","Sergio Espinoza",ruta+"nombre.png",tiempo)
    F.Texto("//input[@id='correo']","carlos28@gmail.com",tiempo)
    F.Texto("//input[@id='telefono']","996654124",tiempo)
    
    # Checkbox
    F.Scroll_xy(0,500)
    F.Click("//input[@id='masculino']",tiempo)
    F.Click_img("//input[@id='terminos']",ruta+"click.png",tiempo)
    
    # ComboxBox
    F.Combo_value("//*[@id='pais']","México",tiempo)
    F.Combo_value_img("//*[@id='ciudad']","CDMX",ruta+"combo.png",tiempo)
    
    F.Combo_label("//*[@id='pais']","Colombia",tiempo)
    F.Combo_label_img("//*[@id='ciudad']","Medellín",ruta+"combo1.png",tiempo)
    
    F.Click_img("(//button[normalize-space()='Enviar'])[1]",ruta+"submit.png",tiempo)
    
        
    
    F.Esperar(2)
    
    context.close()
    browser.close()