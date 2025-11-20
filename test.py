import random

ditt_nummer = input("Vilken siffra gissar du på?")
faktiskt_nummer = random.randrange(1,10)

if ditt_nummer == faktiskt_nummer:
    print("Grattis, du gissade rätt, det var "+faktiskt_nummer)
else:
    print("Tyvärr, det var fel, försök igen.")