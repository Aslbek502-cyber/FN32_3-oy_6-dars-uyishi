try:
    son = input("son kiriting: ").split()
    res = list(map(int, son))
    natija = list(filter(lambda x: x >  10, res))
    print(natija)
except ValueError as e:
    print(e)