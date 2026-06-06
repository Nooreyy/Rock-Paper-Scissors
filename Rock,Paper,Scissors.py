'''
1=Rock
2=Paper
3=Scissors
'''
import random

computer= random.choice([1,2,3])
print("Choose 'p' for paper\n Choose 'r' for rock\n Choose 's' for scissors")
youstr= input('Enter your choice=')
youdic={'r':1,'p':2,'s':3}
reversedic={1:'Rock',2:'Paper',3:'Scissors'}

you= youdic[youstr]

print(f'You Choose {reversedic[you]}\n Computer Choose {reversedic[computer]}')

if (computer==you):
    print("It's a draw!")
else:
    if(computer==1 and you==2):
        print('You Win!')
    elif(computer==1 and you==3):
        print('You Loose!')
    elif(computer==2 and you==1):
        print('You Loose!')
    elif(computer==2 and you==3):
        print('You Win!')
    elif(computer==3 and you==1):
        print('You Win!')
    elif(computer==3 and you==2):
        print('You Loose!')
    else:
        print('Something went wrong!')