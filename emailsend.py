#importing smtplib
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

#importing details
SENDER_EMAIL="machinapallyshilpa@gmail.com" # your mail
PASS_KEY="wxes esgz aawz bdlb" #your passkey here
SMTP_SERVER="smtp.gmail.com"
SMTP_PORT=587

#email send function

def emailSend(to_email:str,header:str,body:str):

    try:

    #mimemultipart object
        msg=MIMEMultipart()
        msg['From']=SENDER_EMAIL
        msg['Subject']=header
        msg['To']=to_email
        msg.attach(MIMEText(body,'plain'))    #add email body


        #server connection
        server=smtplib.SMTP(SMTP_SERVER,SMTP_PORT)
        server.starttls() #server start with security
        server.login(SENDER_EMAIL,PASS_KEY)
        server.sendmail(
            from_addr=SENDER_EMAIL,
            to_addrs_=to_email,
            msg=msg.as_string())
        server.quit()
        print("email send successfull")
    except Exception as e:
        return f"something wrong in email send: {e}"
        

        

