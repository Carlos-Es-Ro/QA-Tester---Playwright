import re
import time
import random
import pytest
import sys
import sysconfig
from playwright.sync_api import Page, expect, Playwright, sync_playwright
from funciones import Funciones_Globales

# TODA MAQUINA LLEGA CON UNA MEMORIA VACIA


## Correr Tests inhabilitando marcado
# pytest multiples_test.py -s -v

## Correr multiples pruebas
# pytest multiples_test.py -s -v --browser-channel=chrome -n 4

# Reportes
# pytest -s -v Reporte.py -n 6 --html=reportOne.html

# Reportes detalle error
# pytest -s -v Reporte.py -n 6 --html=reportTwo.html --self-contaied-html --capture=tee-sys 

# Variables globales
tiempo=0.5 # Define el tiempo entre acción
ruta="Imagenes/Session/"


# Colocar valores multiples - Forma 1
@pytest.mark.parametrize("nom,ape,email",[("rodrigo","villanueva","rodrigo@gmail.com"),("juan","Perez","juan@gmail.com"),("Erika","Paz","erika@gmail.com"),("Erika","Lopez","erika@gmail.com")])
def testParametrizar1(set_up_parametrizar,nom,ape,email) -> None:
    page=set_up_parametrizar
    
    F=Funciones_Globales(page)
    F.Validar_titulo_pagina("Formulario TEST-QA",tiempo)
    
    F.Texto("(//input[@id='nombre'])[1]",nom,tiempo)
    F.Texto("(//input[@id='apellido'])[1]",ape,tiempo)
    F.Texto("(//input[@id='email'])[1]",email,tiempo)

    F.Esperar(2)
        
# Colocar valores multiples - Forma 2
data = [("rodrigo","villanueva","rodrigo@gmail.com"),("juan","Perez","juan@gmail.com"),("Erika","Paz","erika@gmail.com"),("Erika","Lopez","erika@gmail.com"),]
@pytest.mark.parametrize("nom,ape,email",data)
def testParametrizar2(set_up_parametrizar,nom,ape,email) -> None:
    page=set_up_parametrizar
    
    F=Funciones_Globales(page)
    F.Validar_titulo_pagina("Formulario TEST-QA",tiempo)
    
    F.Texto("(//input[@id='nombre'])[1]",nom,tiempo)
    F.Texto("(//input[@id='apellido'])[1]",ape,tiempo)
    F.Texto("(//input[@id='email'])[1]",email,tiempo)

    F.Esperar(2)
        
# Colocar valores multiples - Forma 3
data = {
    'argnames':'nom,ape,email',
    'argvalues':[("rodrigo","villanueva","rodrigo@gmail.com"),("juan","Perez","juan@gmail.com"),("Erika","Paz","erikapaz@gmail.com"),("Erika","Lopez","erikalo@gmail.com"),]
}

@pytest.mark.parametrize(**data)
def testParametrizar3(set_up_parametrizar,nom,ape,email) -> None:
    page=set_up_parametrizar
    
    F=Funciones_Globales(page)
    F.Validar_titulo_pagina("Formulario TEST-QA",tiempo)
    
    F.Texto("(//input[@id='nombre'])[1]",nom,tiempo)
    F.Texto("(//input[@id='apellido'])[1]",ape,tiempo)
    F.Texto("(//input[@id='email'])[1]",email,tiempo)

    F.Esperar(2)
