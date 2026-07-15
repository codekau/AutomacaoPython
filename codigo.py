# ListaLinks --> TODOS os itens da planilha
# link --> item ESPECÍFICO da planilha
# Sistema de descanso de resposta utilizando random para evitar padrão e banimento do número

import pyautogui
import time
import random
import pyperclip

pyautogui.PAUSE = 2
pyautogui.FAILSAFE = True


def ler_Listalinks():
    with open("numeros.txt", "r") as arquivo:
        return arquivo.read().splitlines()


# ===========================
# MENSAGENS
# ===========================

# Variação 1
msgUm = "Opa, boa tarde!"
msgDois = "Vi o perfil de vocês no Instagram e notei que vocês ainda não possuem um site próprio para apresentar serviços, informações e contato com novos clientes."
msgTres = "Trabalho desenvolvendo sites para o nicho de empresas regionais e gostaria de explicar melhor como funciona, é nesse número mesmo?"

# Variação 2
msgUmV2 = "Opa! Tudo bem?"
msgDoisV2 = "Estava dando uma olhada no perfil digital de vocês e notei algumas brechas que poderiam estar trazendo mais contatos pela internet."
msgTresV2 = "Antes de qualquer coisa, queria saber: vocês estão buscando atrair mais clientes através do Google ou das redes sociais atualmente?"

# Variação 3
msgUmV3 = "Olá, boa tarde."
msgDoisV3 = "Estava analisando o perfil de vocês e percebi que boa parte das vendas provavelmente acontece pelo WhatsApp. Hoje muitos clientes acabam procurando também no Google e isso influencia muito no final do mês."
msgTresV3 = "Vocês já possuem alguma estrutura para aparecer nessas pesquisas ou centralizar os pedidos online?"


# ===========================
# LISTAS DE MENSAGENS
# ===========================

mensagens1 = [
    msgUm,
    msgUmV2,
    msgUmV3
]

mensagens2 = [
    msgDois,
    msgDoisV2,
    msgDoisV3
]

mensagens3 = [
    msgTres,
    msgTresV2,
    msgTresV3
]




# ===========================
# PEGAR LINKS
# ===========================

Listalinks = ler_Listalinks()
Listalinks = [link.strip() for link in Listalinks if link.strip()]


# ===========================
# LOOP PRINCIPAL
# ===========================

for link in Listalinks:

    link = link.strip()

    if not link:
        continue

    time.sleep(random.randint(4, 10))

    # clicar no contato fixado (TOPO)
    pyautogui.click(x=475, y=456)
    time.sleep(random.randint(2, 4))

    # escrever o link
    pyautogui.write(link)
    time.sleep(random.randint(3, 9))

    pyautogui.press("enter")
    time.sleep(random.randint(2, 6))

    # clicar no link enviado
    pyautogui.click(x=1708, y=1012)
    time.sleep(random.randint(3, 7))

    #click de segurança, caso o link do numero não abra corretamente
    pyautogui.click(x=1504, y=932)
    time.sleep(random.randint(3, 8))

    # clicar no campo de mensagem
    pyautogui.click(x=1681, y=860)
    time.sleep(random.randint(3, 7))

    # PRIMEIRA MENSAGEM
    pyperclip.copy(random.choice(mensagens1))
    pyautogui.hotkey("ctrl", "v")
    pyautogui.press("enter")
    time.sleep(random.randint(2, 6))

    # SEGUNDA MENSAGEM
    pyperclip.copy(random.choice(mensagens2))
    pyautogui.hotkey("ctrl", "v")
    pyautogui.press("enter")
    time.sleep(random.randint(3, 9))

    # TERCEIRA MENSAGEM
    pyperclip.copy(random.choice(mensagens3))
    pyautogui.hotkey("ctrl", "v")
    pyautogui.press("enter")

    # Espera antes do próximo contato
    time.sleep(random.randint(7, 14))