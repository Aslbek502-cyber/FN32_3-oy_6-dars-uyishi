gap = input("gap kiriting: ").split()

res = filter(lambda x: len(x) > 5, gap)
natija = (" - ").join(res)
print(natija)
