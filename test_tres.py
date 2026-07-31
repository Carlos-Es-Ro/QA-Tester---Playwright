import re
import time
from playwright.sync_api import Page, expect, Playwright, sync_playwright

#def test_input2(page: Page):
def test_input2(playwright: Playwright) -> None:
    browser=playwright.chromium.launch(headless=False, slow_mo=500)
    context=browser.new_context(record_video_dir="Videos/Input")
    context=browser.new_context(
        viewport={'width':340, 'height':500}
    )
    
    context=browser.new_context(record_video_dir="f") 
    page=context.new_page()
    
    page.goto("http://127.0.0.1:5500/Playwright/Ejemplos/formulario_prueba.html")
    expect(page).to_have_title("Formulario TEST-QA")
    
    page.set_default_timeout(5000)
    
    nombre=page.locator("#nombre")
    expect(nombre).to_be_visible()
    page.locator("#nombre").fill("Sergio")
    

    #Encerrar elemento APELLIDO en una variable
    apellidos=page.locator("#apellido")
    
    #Esperamos que el elemento apellido sea visible
    #Visible
    expect(apellidos).to_be_visible()
    
    #Enabled -> El campo debe estar activo
    expect(apellidos).to_be_enabled()
    page.locator("#apellido").fill("Romero")
    
    emails=page.locator("#email")
    
    expect(emails).to_be_enabled()
    
    #Empty tiene que estar vacio
    expect(emails).to_be_empty()
    
    #Cotiene el ID
    expect(emails).to_have_id("email")
    page.locator("#email").fill("carlos@gmail.com")    
    
    page.locator("#numero").fill("1234567")
    
    
    page.locator("#direccion").fill("Direccion de prueba")
    
    
    page.locator("#descripcion").fill("Descripcion de texto")

    
    boton=page.locator("#submit")
    
    print(boton)
    if boton:
        print("Si encontro el boton")
        page.locator("#submit").click()
    else:
        print("No se encontro el Boton") 
          
        
    gracias=page.locator("#gracias")
    expect(gracias).to_contain_text("Gracias")
    
    # Cerrar context y navegador
    context.close()
    browser.close()