import re
import time
import random
import pytest
import sys
import sysconfig
from playwright.sync_api import Page, expect, Playwright, sync_playwright
from funciones import Funciones_Globales

# TODA MAQUINA LLEGA CON UNA MEMORIA VACIA

# Correr 1 Test a la vez
# ejemplo: pytest multiples_test.py::test_upload

# Correr los Test inhabilitando marcado
# pytest multiples_test.py -s -v

# Variables globales
tiempo=0.5 # Define el tiempo entre acción
ruta="Imagenes/Session/"

def testSession(set_up) -> None:
    page=set_up
    
    F=Funciones_Globales(page)
    F.Validar_titulo_pagina("Swag Labs",tiempo)

def testSession2(set_up) -> None:
    page=set_up
    
    F=Funciones_Globales(page)
    F.Validar_titulo_pagina("Swag Labs",tiempo)
    
    F.Click("(//button[@id='add-to-cart-sauce-labs-backpack'])[1]",tiempo)
    F.Click("(//button[@id='add-to-cart-sauce-labs-bike-light'])[1]",tiempo)
    F.Esperar
    
def testSession3(set_up) -> None:
    page=set_up
    
    F=Funciones_Globales(page)
    F.Validar_titulo_pagina("Swag Labs",tiempo)
    
    F.Click("(//button[normalize-space()='Open Menu'])[1]",tiempo)
    F.Click("(//a[normalize-space()='Reset App State'])[1]",tiempo)
    F.Click("(//button[normalize-space()='Close Menu'])[1]",tiempo)
    F.Esperar
    
    
def testRemove(set_up) -> None:
    page=set_up
    
    F=Funciones_Globales(page)
    F.Validar_titulo_pagina("Swag Labs",tiempo)
    
    F.Click("(//button[@id='remove-sauce-labs-backpack'])[1]",tiempo)
    F.Click("(//button[@id='remove-sauce-labs-bike-light'])[1]",tiempo)
    F.Click("(//button[normalize-space()='Open Menu'])[1]",tiempo)
    F.Click("(//a[normalize-space()='Logout'])[1]",tiempo)
    F.Esperar(2)
        
