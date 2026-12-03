a=int(input("Purchase amount:"))
if a>10000:
    print("20%discount:",a*(20/100))
elif 5000<a<10000:
    print("10%discount:",a*(10/100))
elif 2000<a<5000:
    print("5%discount:",a*(5/100))
else:
    print("No discount")
