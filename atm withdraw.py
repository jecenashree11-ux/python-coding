b=int(input("Balance:"))
w=int(input("Withdrawal amt:"))
if w>0 and w%100==0:
    if b-w>=1000:
        print("Withdraw valid")
    else:
        print("Balance insufficient")
        b-=w
else:
    print("Withdraw denied")
print("Balance:",b )
