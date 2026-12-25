numbers = [12, 7, 8, 15, 20, 31, 44, 9, 16, 25]

def juft(el):
    return el % 2 == 0

res = list(filter(juft, numbers))

print(res)