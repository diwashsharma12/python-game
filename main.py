import random
"""
1 for snake
-1 for water
0 for gun
"""
computer=random.choice([1,-1,0])
your_choice=input("Enter your choice: ")
dict_1={"snake":1,"water":-1,"gun":0}
you=dict_1[your_choice]
comp_dict={1:"snake",-1:"water",0:"gun"}
comp=comp_dict[computer]
print(f"You choose {your_choice}")
print(f"Computer choose {comp}")
if(you==computer):
    print("It's a draw!")
else:
    if(you==1 and computer==-1):
        print("You won!")
    elif(you==1 and computer==0):
        print("Computer won!")
    elif(you==-1 and computer==1):
        print("Computer won!")
    elif(you==-1 and computer==0):
        print("You won!")
    elif(you==0 and computer==1):
        print("You won!")
    elif(you==0 and computer==-1):
        print("Computer won!")

