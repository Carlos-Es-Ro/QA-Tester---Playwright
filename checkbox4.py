import re
import time
from playwright.sync_api import Page, expect, Playwright, sync_playwright

#def test_input2(page: Page):
def test_checkbox(playwright: Playwright) -> None:
    browser=playwright.chromium.launch(headless=False, slow_mo=400)
    #context=browser.new_context(record_video_dir="Videos/Checkbox3")
    context=browser.new_context(
        viewport={'width':1500, 'height':800},
        record_video_dir = "Videos/Checkbox"
        
    )
    page = context.new_page()
    
    # Conectamos pagina
    page.goto("https://rodrigovillanueva.com.mx/laboratorio/modulo10_datatables.html")
    expect(page).not_to_have_title("Módulo 10")
     
    # Tiempo espera
    page.set_default_navigation_timeout(10000) 
    
    
    
    # Nombre
    
    # page.locator("(//input[@id='nombre'])[1]").fill("Carlos Espinoza") 
    # page.locator("//*[@id='correo']").fill("carlosespinoza2897@gmail.com")
    # page.locator("(//input[@id='telefono'])[1]").fill("985412458")
    
    # Scroll pagina
    # page.mouse.wheel(0,500)  # Coordenadas 0 = x , 400 = y
    # Tiempo pausa
    # time.sleep(1)
    
    # Checkbox
    #Seleccionar bucle
    
    # for i in range (1,6):
        
    #     # Con variable
        
    #     # salida=f"(//input[@type='checkbox'])[{i}]"
    #     # print(salida)
    #     # page.locator(salida).click()
        
    #     page.locator(f"(//input[@type='checkbox'])[{i}]").click()
        
    #     # Si el check igual 2 pasa siguiente pagina
    #     if i==2:
    #         page.locator("(//a[normalize-space()='2'])[1]").click()
        
    #     # Si el check igual 4 pasa siguiente pagina    
    #     if i==4:
    #         page.locator("(//a[normalize-space()='3'])[1]").click()
        
    #     time.sleep(0.700)
        
    for i in range (1,6):
        page.locator(f"(//input[@type='checkbox'])[{i}]").click()
        
        if i == 5:
            page.locator("(//a[normalize-space()='2'])[1]").click()
            for x in range(1,6):
                page.locator(f"(//input[@type='checkbox'])[{x}]").click()
                
                page.locator("//input[@type='search']").fill("Diego")
    #Deseleccionar
    
    # time.sleep(2)
    
    # page.locator("(//input[@id='terminos'])[1]").check()
    # page.locator("(//input[@id='terminos'])[1]").uncheck()
    
    # assert page.locator("(//input[@id='terminos'])[1]").is_checked() is False
