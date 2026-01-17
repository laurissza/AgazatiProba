
print("I/A, B: ")

orak_szama=int(input("Hány órát tanulsz kb. egy héten? "))

print("I/C: ")

if orak_szama <0:
    print("Hibás adat.")
elif orak_szama >0 and orak_szama <=4:
    print("Nem elegendő a felkészülés.")
elif orak_szama >=5 and orak_szama >=9:
    print("Megfelelő felkészülés.")
else:
    ("Kiemelkedő szorgalom!")