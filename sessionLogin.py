import re
import time
import random
import pytest
import sys
import sysconfig
from playwright.sync_api import Page, expect, Playwright, sync_playwright
from funciones import Funciones_Globales

# TODA MAQUINA LLEGA CON UNA MEMORIA VACIA



# Correr Tests inhabilitando marcado
# pytest multiples_test.py -s -v

# Correr multiples pruebas
# pytest multiples_test.py -s -v --browser-channel=chrome -n 4

# Variables globales
tiempo=0.5 # Define el tiempo entre acción
ruta="Imagenes/Session/"

def testSession(set_up):
    page=set_up
    
    F=Funciones_Globales(page)
    F.Validar_titulo_pagina("Swag Labs",tiempo)

def testAddToCard(set_up) -> None:
    page=set_up
    
    F=Funciones_Globales(page)
    F.Validar_titulo_pagina("Swag Labs",tiempo)
    
    F.Click("(//button[@id='add-to-cart-sauce-labs-backpack'])[1]",tiempo)
    F.Click("(//button[@id='add-to-cart-sauce-labs-bike-light'])[1]",tiempo)
    F.Esperar(1)
    
def testResetApp(set_up):
    page=set_up
    
    F=Funciones_Globales(page)
    F.Validar_titulo_pagina("Swag Labs",tiempo)
    
    F.Click("(//button[normalize-space()='Open Menu'])[1]",tiempo)
    F.Click("(//a[normalize-space()='Reset App State'])[1]",tiempo)
    F.Click("(//button[normalize-space()='Close Menu'])[1]",tiempo)
    F.Esperar(1)
    
    
def testRemove(set_up):
    page=set_up
    
    F=Funciones_Globales(page)
    
    F.Click("(//button[@id='remove-sauce-labs-backpack'])[1]",tiempo)
    F.Click("(//button[@id='remove-sauce-labs-bike-light'])[1]",tiempo)
    F.Click("(//button[normalize-space()='Open Menu'])[1]",tiempo)
    F.Click("(//a[normalize-space()='Logout'])[1]",tiempo)
    F.Esperar(5)
    
    
# BUG VALIDACIÓN NOMBRE
    
def test_sesion_val_nom(set_up_val_nom):
    page=set_up_val_nom
    
    F=Funciones_Globales(page)
    texto=F.Validar_texto("(//h3[contains(text(),'Epic sadface: Username and password do not match any user in this service')])[1]","Username and password do not match any user in this service",tiempo)
    
    texto_esperar="Username and password do not match any user in this service"
    assert texto_esperar in str(texto), "Error Nombre Validando"
    return texto.text_content()
        
        
def test_sesion_val_password(set_up_val_password):
    page=set_up_val_password
    
    F=Funciones_Globales(page)
    texto=F.Validar_texto("(//h3[contains(text(),'Epic sadface: Username and password do not match any user in this service')])[1]","Username and password do not match any user in this service",tiempo)
    
    texto_esperar="Username and password do not match any user in this service"
    assert texto_esperar in str(texto), "Error password invalid"
    
        