import smtplib #simple mail transfer protocol library

sender = "josekpo99@gmail.com" 
receiver = "josekpo99@gmail.com"
password = "42160673jose"
subject = "Python email test"
body = "Let's see how this works"

message = f"""From: {sender} 
To:  {receiver} 
Subject: {subject}
{body}
"""#triple cuotes: abarca multiples lineas de texto

server = smtplib.SMTP("smtp.gmail.com", 587) #The default submission port for email is port 587
server.starttls()

try:
    server.login(sender, password)
    print("Logged in")
    server.sendmail(sender, receiver, message)
    print("Email has been sent!")
#No funciona porque hay que activar less secure app access en google. No lo hago por seguridad.
except smtplib.SMTPAuthenticationError:
    print("Unable to sign in")