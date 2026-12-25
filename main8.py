try:
    son = input("sonlar kirting: ").split(", ")

    res = list(map(int, son))

    for i in res:
        if i < 1 or i > 5:
            raise ValueError("baho 1 dan 5gacha bo'lishi kerak")

    res2 = list(filter(lambda a: a in [4, 5], res))
    print(res2)
except  ValueError as e:
    print(e)