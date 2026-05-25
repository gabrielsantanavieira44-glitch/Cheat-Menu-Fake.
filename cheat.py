import time

def loading():
    print("carregando.")
    time.sleep(1)
    print("carregando..")
    time.sleep(1)
    print("carregando...")
    time.sleep(1)

def aimlock():
    loading()
    print("aimlock ativado!")

def noclip():
    loading()
    print("noclip ativado!")

def esp():
    loading()
    print("esp ativado!")

while True:
    print("\n--Cheat Menu--")
    print("1: Aimlock")
    print("2: Noclip")
    print("3: Esp")
    print("0: Sair")

    cheat = input("Escolha: ")

    if cheat == "1":
        aimlock()
    elif cheat == "2":
        noclip()
    elif cheat == "3":
        esp()
    elif cheat == "0":
        print("saindo...")
        time.sleep(1)
        break
    else:
        print("invalido")