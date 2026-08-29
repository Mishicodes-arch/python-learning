n1=float(input("ENTER 1ST NO.:"))
o=input("ENTER THE OPERATOR (+,-,*,/):")
n2=float(input("ENTER 2MD NO.:"))

if o == "+":
  print("THE SUM OF NUMBERS IS =",n1+n2)
elif o == "-":
  print("THE DIFFERENCE OF NUMBERS IS =",n1-n2)
elif o == "*":
  print("THE PRODUCT OF NUMBERS IS =",n1*n2)
elif o == "/":
  print("THE QUOTIENT OF NUMBERS IS =",n1/n2)
else:
  print("INVALID OPERATOR)
