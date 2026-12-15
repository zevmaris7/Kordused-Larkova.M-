# 1. Lihtsad aritmeetilised tehted

arv1 = int(input("Sisesta arv1: "))
arv2 = int(input("Sisesta arv2: "))
arvutus = input("Vali arvutus: ")


def arithmetic(arv1, arv2, arvutus):
    if arvutus == "+":
        return arv1 + arv2
    elif arvutus == "-":
        return arv1 - arv2
    elif arvutus == "*":
        return arv1 * arv2
    elif arvutus == "/":
        return arv1 / arv2
    else:
        return "Tundmatu tehe!"


print(arithmetic(arv1, arv2, arvutus))


# 2. Ruut


# 3. Aastaajad

kuu = int(input("Sisesta kuu (1-12): "))


def season(kuu):
    if kuu == 12 or kuu == 1 or kuu == 2:
        return "talv"
    elif kuu == 3 or kuu == 4 or kuu == 5:
        return "kevad"
    elif kuu == 6 or kuu == 7 or kuu == 8:
        return "suvi"
    elif kuu == 9 or kuu == 10 or kuu == 11:
        return "sügis"
    else:
        return "Tundmatu kuu!"


print(season(kuu))

# 4. Keskmine arv

def average(numbers):
    if len(numbers) == 0:
        return None
    return sum(numbers) / len(numbers)


print(average([2, 4, 9]))
print(average([]))

# 9. Tervitus

nimi = input("Sisesta nimi: ")
keel = input("Sisesta keel (et/en): ")


def greet(nimi, keel="et"):
    if keel == "et":
        return f"Tere, {nimi}!"
    elif keel == "en":
        return f"Hello, {nimi}!"
    else:
        return f"Tere, {nimi}!"


print(greet(nimi, keel))

# 8. Paaris või paaritu

arv = int(input("Sisesta arv: "))


def is_even(arv):
    if arv % 2 == 0:
        return True
    else:
        return False


print(is_even(arv))