import re
from playwright.sync_api import Page, expect

def test_dos(page: Page):
    page.goto("https://demoqa.com/")
    expect(page).to_have_title("demosite")
    
    # boton uno
    page.locator("text=Elements").click()
    page.screenshot(path="Imagenes/boton_uno_click.png")
    
    
    # Comprobar direccion URL de pagina ELEMENTS
    expect(page).to_have_url(re.compile(".*elements")) 
      
    # Seleccionar campo TEXT BOX - CAPTURAR IMAGEN  
    page.locator("text=Text Box").click()
    page.screenshot(path="Imagenes/boton_dos_click.png")
    
    # Comprobar direccion de FORMULARIO
    expect(page).to_have_url(re.compile(".*text-box"))
    
    
    # Llenar input NAME - CAPTURAR IMAGEN
    page.locator("//input[@id='userName']").fill("Rodrigo")
    page.screenshot(path="Imagenes/texto_nombre.png")
    
    # Llenar input EMAIL - CAPTURAR IMAGEN
    page.locator("//input[@id='userEmail']").fill("rodrigo@gmail.com")
    page.screenshot(path="Imagenes/texto_email.png")
    
    page.locator("#currentAddress").fill("Dirección uno demo")
    page.screenshot(path="Imagenes/texto_dirección.png")
    
    page.locator("//textarea[@id='permanentAddress']").fill("Dirección dos permanente")
    page.screenshot(path="Imagenes/texto_dirección_dos.png")
    
    page.locator("//button[@id='submit']").click()
    page.screenshot(path="Imagenes/boton_cargar.png")