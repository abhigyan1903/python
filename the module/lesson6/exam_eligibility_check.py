#lets check if you are eligible to take your examin ation
med_cause=input("Was the reason a medical cause,please answer in yes or no :")
a=int(input("please mention your attendance"))
if med_cause=="yes":
     print("you are allowed to take part in the examintaion")
else:
    if a<=5:
        print("you are allowed to take part in examination")
    else:
        print("you not allowed to take pAart in examination")