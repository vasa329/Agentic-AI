'''
we want to send Automated Email using python by adding attachment(file)
'''
import smtplib
import email
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os
#same include mailwith subject code
From = "vasanthikalavakuri@gmail.com"
To = "kankanalaakshitha2004@gmail.com"
Subject="Email Automation using python-Single User Attachment"
app_password = 'hbwz jgxd oeqo tmph'
body = "In this project we will understnad how python can be useful in real world applications"
attach = "sampleemail.py"#give your attachment name
msg = MIMEMultipart()
msg['from']=From
msg['To'] = To
msg['Subject'] = Subject
msg.attach(MIMEText(body))
#now we need to add file attachment
part = MIMEBase('application','octet-stream')
part.set_payload(open(attach,'rb').read())
encoders.encode_base64(part)
part.add_header('Content-Disposition','attachment ;filename="%s"' %(os.path.basename(attach)))
msg.attach(part)
text=msg.as_string(part)
#start the server communication
server=smtplib.SMTP('smtp.gmail.com',587)
server.starttls()
server.login(From,app_password)
server.sendmail(From,To,text)
print("Mail Sent")
server.quit()



