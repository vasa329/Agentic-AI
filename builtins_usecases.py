
#use Random module-->Rock,Paper,scissors
import random
player1 = input('Enter the choice:-->Rock,paper,Scissor').lower()
player2 = random.choice(['Rock','Paper','scissor']).lower()
print("Player2 Selection",player2)
if player1 =='rock'and player2 == 'paper':
    print("player2 winner")
elif player1 == 'paper' or player2=='scissors':
    print("player2 winner")
elif player1 == 'scissors' or player2=='rock':
    print("player2 winner")
elif player1==player2:
    print("Its a Tie")
else:
    print("player1 winner")

'''#Task-->Build a game generator sequence-->choice menu
#task2-->rock paper sissor game
#task3-->story generator(random.choice())[when,what,how,who,where]
#task3-->otp generate to email
#task4-->BMI calculation

#Build our own QR Codepip install PyQRCode
import pyqrcode
#take a link for which qrcode to be generated
link="https://www.linkedin.com/in/vasanthikalavakuri"
qr=pyqrcode.create(link)
print(qr)
qr.png("myqr.png",scale=15
'''
    
