import re
import time
import random
from playwright.sync_api import Page, expect, Playwright, sync_playwright
from funciones import Funciones_Globales


# Variables globales
tiempo=1.5
ruta="Imagenes/select2/"

def test_select2(playwright: Playwright) -> None:
    browser=playwright.chromium.launch(headless=False, slow_mo=tiempo)
    #context=browser.new_context(record_video_dir="Videos/Checkbox3")
    context=browser.new_context(
        viewport={'width':1500, 'height':800},
        #record_video_dir = "Videos/Checkbox"

    )
    page = context.new_page()
    page.goto("https://rodrigovillanueva.com.mx/laboratorio/modulo2_formularios.html")
    
     
    page.set_default_timeout(5000)
    
    # Variable agregar sting random
    numA2=random.sample(range(1,100000),6)
    
    # Creando nuestro Objeto de tipo funciones Globales
    F=Funciones_Globales(page)
    
    F.Validar_titulo_pagina("Módulo 2 - Formularios Avanzados")

    # Validar URL
    F.Validar_url("https://rodrigovillanueva.com.mx/laboratorio/modulo2_formularios.html",tiempo)
    
    #F.Scroll_xy(0,800,1)
    #F.Esperar(10)
    
    # Nombre Correo Número

    F.Texto_img("//input[@id='nombre']","Sergio Espinoza"+str(numA2[0]),ruta+"nombre"+str(numA2[0])+".png",tiempo)
    F.Texto("//input[@id='correo']","carlos28@gmail.com",tiempo)
    F.Texto("//input[@id='telefono']","9964"+str(numA2[0]),tiempo)
    
    
    # Combo Label
    F.Combo_label("//*[@id='pais']","Colombia",tiempo)
    # F.Combo_label_img("//*[@id='ciudad']","Medellín",ruta+"combo1.png",tiempo)
    
    # Metodo Random
    numA=random.sample(range(1,4),1)
    print(numA[0]) 
    
    if numA[0]==1:
        print("es el uno")
        F.Combo_label_img("//*[@id='ciudad']","Bogotá",ruta+"combo1.png",tiempo)
    elif numA[0]==2:
        print("es el dos")
        F.Combo_label_img("//*[@id='ciudad']","Medellín",ruta+"combo2.png",tiempo)
    elif numA[0]==3:
        print("es el tres")
        F.Combo_label_img("//*[@id='ciudad']","Cali",ruta+"combo3.png",tiempo)
        
    # Checkbox
    F.Scroll_xy(0,500)
    F.Click("//input[@id='masculino']",tiempo)
    F.Click_img("//input[@id='terminos']",ruta+"click.png",tiempo)    
    
    # Submit
    F.Click_img("(//button[normalize-space()='Enviar'])[1]",ruta+"nombre"+str(numA2[0])+".png",tiempo)
    
        
    
    F.Esperar(2)
    
    context.close()
    browser.close()