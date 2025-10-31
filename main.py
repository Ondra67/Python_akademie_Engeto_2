
import random

def vytvor_nahodne_cislo():
    """funkce vytvori nahodne 4-mistne cislo, 
    ktere nezacina 0 a kazde cislo je zaroven unikatni.
    """
    nahodne_cislice = []
   
    prvni_cislo = random.choice(range(1,10))
    nahodne_cislice.append(prvni_cislo)
        
    while len(nahodne_cislice) < 4:
        dalsi_cisla = random.choice(range(0,10))
        if dalsi_cisla in nahodne_cislice:
            continue
        else:
            nahodne_cislice.append(dalsi_cisla)
    
    nahodne_cislo = str("".join([str(cislo) for cislo in nahodne_cislice]))
    return nahodne_cislo


def kontrola_zadaneho_cisla(vstup):
    """funkce kontroluje zadane cislo od uzivatele podle zadanych kriterii jako delka, 
    jestli obsahuje jen cislice, jestli nezacina nulou a jestli neobsahuje duplicity
    
    """
    if len(vstup) != 4:
        print("Cislo musi obsahovat 4 cislice.")
        return False
    elif not vstup.isnumeric():
        print("Cislo muze obsahovat jen cisla.")
        return False
    elif vstup[0] == "0":
        print("Cislo nesmi zacinat 0.")
        return False
    elif len(set(vstup)) != len(vstup):
        print("Cislo nesmi obsahovat duplicity.")
        return False
    return True

def spocitej_bulls(vstup: str, vytvor_nahodne_cislo: str) -> str:
    """funkce pocita a vraci pocet spravne uhodnutych cisel bulls.
    """
    bull = 0
    for i in range(len(vstup)):
        if vstup[i] == vytvor_nahodne_cislo[i]:
            bull += 1

    if bull == 1:
        return "1 bull"
    else:
        return f"{bull} bulls"


def spocitej_cows(vstup: str, vytvor_nahodne_cislo: str) -> str:
    """funkce pocita a vraci pocet spravne uhodnutych cisle cows.
    """
    cows = 0
    pouzite_pozice = []
    for i in range(len(vstup)):
        if vstup[i] == vytvor_nahodne_cislo[i]:
            pouzite_pozice.append(i)


    for i in range(len(vstup)):
        if vstup[i] != vytvor_nahodne_cislo[i]:
            for c in range(len(vytvor_nahodne_cislo)):
                if c not in pouzite_pozice and vstup[i] == vytvor_nahodne_cislo[c]:
                    cows += 1
                    pouzite_pozice.append(c)
                    break

        
    if cows == 1:
        return "1 cow"
    else:
        return f"{cows} cows"
    

def hrani_hry():
    """funkce spousti celou hru, vypisuje uvodni text ke hre. Pri spravnem uhodnuti
    cisla na pozici bulls nebo cows vypisuje tento vysledek. 
    """
    hadane_cislo = vytvor_nahodne_cislo()
    pokusy = 0

    print("Ahoj! \n-----------------------------------------------")
    print("Vygeneroval jsem 4 nahodna cisla.\nPojd hrat hru bulls and cows.")
    #print(f"DEBUG cislo {hadane_cislo}")
    while True:
        vstup = input("Vloz cislo: ")
        if not kontrola_zadaneho_cisla(vstup):
            continue
        
        pokusy += 1

        bulls = spocitej_bulls(vstup, hadane_cislo)
        cows = spocitej_cows(vstup, hadane_cislo)
        print(f"{bulls}, {cows}")

        if bulls == "4 bulls":
            print(f"Spravne, uhodl jsi cislo na {pokusy} pokusy!")
            break

def opakovani_hry():
    """funkce znovu spousti hru v pripade spravne uhodnuteho cisla na zaklade smycky while.
    """
    while True:
        hrani_hry()
        if input("Chces hrat jeste jednou? (a/n): ").lower() == "n":
            break    

opakovani_hry()




