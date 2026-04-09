#importando a biblioteca 

import pyautogui
import time
import pandas

pyautogui.PAUSE = 0.5
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
# PASSO 1 - Entrar no site da empresa 
# abrindo o navegador 
pyautogui.press("win")
pyautogui.write("edge")
pyautogui.press("enter")

pyautogui.write(link)
pyautogui.press('enter')
time.sleep(3)


# Passo 2 - Login
pyautogui.click(726,478)
pyautogui.write("pythonimpressionador@gmail.com")

pyautogui.press("tab")

pyautogui.click(780, 580)
pyautogui.write("sua senha")

pyautogui.press("tab")
pyautogui.press("enter")
time.sleep(4)

# Passo 3 - Abrir a base de dados 
tabela = pandas.read_csv("produtos.csv")

for linha in tabela.index:
# Passo 4 - Cadastrar um produto
    pyautogui.click(726, 312)
    pyautogui.write(str(tabela.loc[linha, "codigo"]))
    pyautogui.press("tab")

    pyautogui.write(str(tabela.loc[linha,"marca"]))
    pyautogui.press("tab")

    pyautogui.write(str(tabela.loc[linha, "tipo"]))
    pyautogui.press("tab")

    pyautogui.write(str(tabela.loc[linha, "categoria"]))
    pyautogui.press("tab")

    pyautogui.write(str(tabela.loc[linha, "preco_unitario"]))
    pyautogui.press("tab")

    pyautogui.write(str(tabela.loc[linha, "custo"]))
    pyautogui.press("tab")
    if "obs" != "nan":      
        pyautogui.write(str(tabela.loc[linha, "obs"]))
    pyautogui.press("tab")



    pyautogui.press("enter")
    pyautogui.scroll(5000)



# Passo 5 - Repetir o cadastro até acabar



