import time

ativados = []  # Cheats falsos ativados

def loading():
    print("carregando.")
    time.sleep(1)
    print("carregando..")
    time.sleep(1)
    print("carregando...")
    time.sleep(1)

def aimlock():
    loading()
    print("AimLock ativado!")
    ativados.append("AimLock")

def noclip():
    loading()
    print("NoClip ativado!")
    ativados.append("NoClip")

def esp():
    loading()
    print("Esp ativado!")
    ativados.append("Esp")

while True:
    print("\n--Cheat Menu--")
    print("1: Aimlock")
    print("2: Noclip")
    print("3: Esp")
    print("4: Mostrar Cheats Ativados")
    print("0: Sair")

    c = input("Escolha: ") #escolha do Cheat menu

    if cheat == "1":
        aimlock()
    elif cheat == "2":
        noclip()
    elif cheat == "3":
        esp()
    elif cheat == "4":
        print(ativados)
    elif cheat == "0":
        print("saindo...")
        break
    else:
        print("invalido")