import re
import time
import random
import pytest
import sys
import sysconfig
from playwright.sync_api import Page, expect, Playwright, sync_playwright
from funciones import Funciones_Globales

# Correr 1 Test a la vez
# ejemplo: pytest multiples_test.py::test_upload

# Correr los Test inhabilitando marcado
# pytest multiples_test.py -s -v

# Variables globales
tiempo=0.5 # Define el tiempo entre acción
ruta="Imagenes/upload/"
pdf1="C:/Users/carlo/Downloads/Certificado.pdf"
numA2=random.sample(range(1,100000),6)
numA3=random.sample(range(1,100000),6)


def test_inicio(set_up) -> None:
    
    page=set_up  
    
    # Creando nuestro Objeto de tipo funciones Globales
    F=Funciones_Globales(page)
    
    F.Validar_titulo_pagina("Upload Files Pruebas QA")
    
    F.Scroll_xy(0,400)
    F.Esperar(tiempo)
 
    
    
# Si tiempo es mayor, saltar función    
# Esta función fallará 
## La utilizamos cuando hay soluciones que requieren mas tiempo
#@pytest.mark.xfail(reason="No es cargando la validación de la URL")
#@pytest.mark.skipif(tiempo>=1.5, reason="No se ejecuta porque el tiempo es mayor que 1.5")    
# @pytest.mark.skipif(sys.platform=="win32", reason="El test no corre porque la plataforma es de tipo win32")
def test_carga_textos(set_up) -> None:
    page=set_up
    
    # Creando nuestro Objeto de tipo funciones Globales
    F=Funciones_Globales(page)

    F.Texto("(//input[@placeholder='First name'])[1]","Sergio",tiempo)
    F.Texto("(//input[@placeholder='Last name'])[1]","Romero",tiempo)
    F.Texto("(//input[@placeholder='Number'])[1]","9964"+str(numA2[0]),tiempo)
    
    F.Texto("(//input[@id='exampleFormControlInput1'])[1]","correo"+str(numA2[0])+".com",tiempo)
    F.Texto("(//textarea[@id='exampleFormControlTextarea1'])[1]","Texto prueba",tiempo)
    
    #########################
    # Carga textos 
     

# @pytest.mark.skip(reason="Este modulo esta inhabilitado Checkbox")
def test_checkbox(set_up) -> None:
    
    page=set_up
    
    # Creando nuestro Objeto de tipo funciones Globales
    F=Funciones_Globales(page)
    
    # Checkbox
    F.Scroll_xy(0,500)
    F.Click("(//input[@id='defaultCheck1'])[1]",tiempo)
    
    # Calendarios
    F.Texto("(//input[@placeholder='Select date'])[1]","7/17/2026",tiempo)

    # Calendarios 2
    F.Texto("(//input[@placeholder='Select date'])[2]","7/25/2026",tiempo)
    
    
    ###############################
    # Combobox y Calendarios   

# @pytest.mark.skip(reason="Este modulo esta inhabilidado Upload")
def test_upload(set_up) -> None:
    
    page=set_up
    
    # Creando nuestro Objeto de tipo funciones Globales
    F=Funciones_Globales(page)
    # Upload files
    F.Upload_file("(//input[@id='file'])[1]",pdf1,tiempo)
    
    
    F.Esperar(3)
        
    # Submit
    F.Click("(//button[normalize-space()='Submit'])[1]",tiempo)
    
    # Validar URL
    F.Validar_url("http://127.0.0.1:5500/Playwright/Ejemplos/upload_files.html",tiempo)    