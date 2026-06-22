'''signal=input("enter your signal(red/yellow/green:")
if signal.lower()=="red":
  print("STOP")
elif signal.lower()=="yellow":
    print("READY")
elif signal.lower()=="green":
    print("GO")
else:
    print("enter")'''


a=input("enter your name:")
tamil=int(input("enter your tamil mark:"))
eng=int(input("enter your eng mark:"))
mat=int(input("enter your mat mark:"))
sci=int(input("enter yout sci mark:"))
ss=int(input("enter your ss mark:"))
total=tamil+eng+mat+sci+ss
average=total/5
print("Student name:",name)
print("total mark:",total)
print("average:",average)
if average>=90:
    print("Grade:A")
elif average>=85:
    print("Grade:B")
elif average>=70:
    print("Grade:c")
elif average>=86:
    print("Grade:D")
elif average>=50:
    print("Grade:E")
else:
    print("Grade:Fail")
        
        
