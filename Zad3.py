def WskażPowtórki(liczby):
    n = len(liczby)

    if n < 6:
        return (-1, -1)

    sums = {}

    for i in range(n - 2):
        s = liczby[i] + liczby[i + 1] + liczby[i + 2]

        if s in sums:
            return (sums[s], i)

        sums[s] = i

    return (-1, -1)

