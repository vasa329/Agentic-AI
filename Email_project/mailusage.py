'''#Now in this case we will usw email package where we can add subject to the mail and also
#we can give to address..abs
import smtplib
import email
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText#give from address,to address and subject
From ='vasanthikalavakuri@gmail.com'
To = 'manimalanama24@gmail.com'
Subject = "Agentic AI Classes"
msg=MIMEMultipart()
msg['From']=From
msg['To']=To
msg['Subject']=Subject
body="Keep practice and Growing"
msg.attach(MIMEText(body))
#entire message to string format
text=msg.as_string()
#same as previous SMTP usage we will follow
server=smtplib.SMTP('smtp.gmail.com',587)
server.starttls()
server.login('vasanthikalavakuri@gmail.com','hbwz jgxd oeqo tmph')
server.sendmail(From,To,text)
print("Mail Sent")
server.quit()'''

#Send an OTP to user and validate it
import smtplib
import email
import math,random
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText#give from address,to address and subject
From ='vasanthikalavakuri@gmail.com'
To = 'manimalanama24@gmail.com'
Subject = "Agentic AI Classes"
msg=MIMEMultipart()
msg['From']=From
msg['To']=To
msg['Subject']=Subject
digits='0123456789'
OTP=""
for i in range(6):
    OTP+=digits[math.floor(random.random()*10)]
    #print(OTP)
body='your OTP is'+OTP
msg.attach(MIMEText(body))
#entire message to string format
text=msg.as_string()
#same as previous SMTP usage we will follow
server=smtplib.SMTP('smtp.gmail.com',587)
server.starttls()
server.login('vasanthikalavakuri@gmail.com','hbwz jgxd oeqo tmph')
server.sendmail(From,To,text)
print("Mail Sent")
a=input("Enter the OTP received")
if a==OTP:
    print(f'Login Success')

