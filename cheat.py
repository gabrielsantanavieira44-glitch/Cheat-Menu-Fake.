import time

ativados = []  # cheats falsos ativados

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
    ativados.append("aimlock")

def noclip():
    loading()
    print("noclip ativado!")
    ativados.append("noclip")

def esp():
    loading()
    print("esp ativado!")
    ativados.append("esp")

while True:
    print("\n-- cheat menu --")
    print("1: aimlock")
    print("2: noclip")
    print("3: esp")
    print("4: mostrar cheats ativados")
    print("0: sair")

    c = input("escolha: ")

    if c == "1":
        aimlock()
    elif c == "2":
        noclip()
    elif c == "3":
        esp()
    elif c == "4":
        print(ativados)
    elif c == "0":
        print("saindo...")
        break
    else:
        print("invalido")