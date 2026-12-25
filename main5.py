try:
    son1 = int(input("1-sonni kiriting: "))
    son2 = int(input("2-sonni kiriting: "))
    amal = input("amalni kiriting (+, -, *, /)")

    if amal == "+":
        natija = son1 + son2
    elif amal == "-":
        natija = son1 - son2
    elif amal == "*":
        natija = son1 * son2
    elif amal == "/":
        natija = son1 / son2
    else:
        raise ValueError("noto'ri amal kiritildi!")
except ValueError as e:
    print(e)
except ZeroDivisionError as e:
    print(e)
else:
    print(natija)
finally:
    print("Kalkulyator yakunlandi")