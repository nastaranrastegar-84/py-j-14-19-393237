


def shoroo_azmoon(soalha, javabha):
    nomre = 0
    for i in range(len(soalha)):
        print(soalha[i])
        pasokh = input("Javab (a/b/c/d): ")
        if pasokh == javabha[i]:
            nomre = nomre + 5
    return nomre