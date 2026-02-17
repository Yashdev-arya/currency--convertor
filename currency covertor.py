#currency convertor
print("currency convertor")
print("1.INR to USD")
print("2.USD to INR")
print("3.INR to EUR")
print("4.EUR to INR")
choice =int(input("enter yourr choice:"))
amount=float(input("enter anount:"))
USD_rate=83.0
EUR_rate=90.0
if choice==1:
   print("USD:",amount/USD)
elif choice==2:
   print("USD:",amount*USD)
elif choice==3:
   print("USD:",amount/EUR_rate)
elif choice==4:
   print("USD:",amount*EUR_rate)
else:
   print("inavlid choice:")


