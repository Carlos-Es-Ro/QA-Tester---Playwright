import re
import time
import random
import pytest
import sys
import sysconfig
from playwright.sync_api import Page, expect, Playwright, sync_playwright
from funciones import Funciones_Globales

# Variables globales
tiempo=0.5 # Define el tiempo entre acción
url="http://127.0.0.1:5500/Playwright/Ejemplos/formularioPrueba.html"

# @pytest.fixture(scope="function")
# def set_up(playwright: Playwright) -> None:
    
#     browser=playwright.chromium.launch(headless=False, slow_mo=tiempo)
#     context=browser.new_context(
#         viewport={'width':1500, 'height':800},
#         #record_video_dir = "Videos/Checkbox"

#     )
    
#     # Inicia Tracy Viewer
#     context.tracing.start(screenshots=True, snapshots=True, sources=True)
    
#     page = context.new_page()
#     page.goto(url)
#     page.set_default_timeout(5000)

#     # Cierre Tracy Viewer
#     context.tracing.stop(path="trace.zip")
        
#     yield page


@pytest.fixture(scope="session")
def set_up(playwright: Playwright):
    browser=playwright.chromium.launch(headless=False, slow_mo=tiempo)
    context=browser.new_context(
        viewport={'width':1500, 'height':800},
         #record_video_dir = "Videos/Checkbox"

     )
    
    # Inicia Tracy Viewer
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    page = context.new_page()
    page.goto(url)
    page.set_default_timeout(5000)
    
    F=Funciones_Globales(page)    
    F.Validar_titulo_pagina("Swag Labs")
    F.Scroll_xy(0,4000)
    F.Esperar(tiempo)
    
    F.Texto("(//input[@id='user-name'])[1]","standard_user",tiempo)
    F.Texto("(//input[@id='password'])[1]","secret_sauce",tiempo)
    F.Click("(//input[@id='login-button'])[1]",tiempo)
    
    # Cierre Tracy Viewer
    context.tracing.stop(path="trace.zip")
    
    yield page
    
    context.close()
    browser.close()
    
@pytest.fixture(scope="function")
def set_up_val_nom(playwright: Playwright):
    browser=playwright.chromium.launch(headless=False, slow_mo=tiempo)
    context=browser.new_context(
        viewport={'width':1500, 'height':800},
         #record_video_dir = "Videos/Checkbox"

     )
    
    # Inicia Tracy Viewer
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    page = context.new_page()
    page.goto(url)
    page.set_default_timeout(5000)
    
    F=Funciones_Globales(page)    
    F.Validar_titulo_pagina("Swag Labs")
    F.Scroll_xy(0,4000)
    F.Esperar(tiempo)
    
    F.Texto("(//input[@id='user-name'])[1]","standard_use2",tiempo)
    F.Texto("(//input[@id='password'])[1]","secret_sauce",tiempo)
    F.Click("(//input[@id='login-button'])[1]",tiempo)
    
    # Cierre Tracy Viewer
    context.tracing.stop(path="trace.zip")
    
    yield page
    
    context.close()
    browser.close()
    
@pytest.fixture(scope="function")
def set_up_val_password(playwright: Playwright):
    browser=playwright.chromium.launch(headless=False, slow_mo=tiempo)
    context=browser.new_context(
        viewport={'width':1500, 'height':800},
         #record_video_dir = "Videos/Checkbox"

     )
    
    # Inicia Tracy Viewer
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    page = context.new_page()
    page.goto(url)
    page.set_default_timeout(5000)
    
    F=Funciones_Globales(page)    
    F.Validar_titulo_pagina("Swag Labs")
    F.Scroll_xy(0,4000)
    F.Esperar(tiempo)
    
    F.Texto("(//input[@id='user-name'])[1]","standard_user",tiempo)
    F.Texto("(//input[@id='password'])[1]","secret_sauce2",tiempo)
    F.Click("(//input[@id='login-button'])[1]",tiempo)
    
    # Cierre Tracy Viewer
    context.tracing.stop(path="trace.zip")
    
    yield page
    
    context.close()
    browser.close()
    
    
@pytest.fixture(scope="function")
def set_up_parametrizar(playwright: Playwright):
    browser=playwright.chromium.launch(headless=False, slow_mo=tiempo)
    context=browser.new_context(
        viewport={'width':1500, 'height':800},
         #record_video_dir = "Videos/Checkbox"

     )
    
    # Inicia Tracy Viewer
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    page = context.new_page()
    page.goto(url)
    page.set_default_timeout(5000)
    
    F=Funciones_Globales(page)    
    F.Validar_titulo_pagina("Formulario TEST-QA")
    F.Scroll_xy(0,4000)
    F.Esperar(tiempo)
    
    # Cierre Tracy Viewer
    context.tracing.stop(path="trace.zip")
    
    yield page
    
    context.close()
    browser.close()