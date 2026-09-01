'''
step1:-->setting up Gmail App Password
We will use SMTP(Simple Mail Transfer protocol)
#step2:-->using SMTPLIB we start the communication'''

import smtplib
#first we will make the protocol connectio
server = smtplib.SMTP('smtp.gmail.com',587)
print(server)
#start communication
server.starttls()
#we will make the login
server.login('vasanthikalavakuri@gmail.com', 'hbwz jgxd oeqo tmph')
print("login successful")
message="Welcome to my world..This is an Automated Mail..."
#send the mail
server.sendmail('vasanthikalavakuri.com','manimalanama24@gmail.com',message)
print("Sucess")

