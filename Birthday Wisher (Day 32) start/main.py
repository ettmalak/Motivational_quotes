import smtplib, datetime, random

now = datetime.datetime.now()
day = now.weekday()

email = "mettabia862@gmail.com"
password = "milo lnhy gkyh tjzx"

with open("Birthday Wisher (Day 32) start/quotes.txt", "r") as f:
    lines=f.readlines()

random_quote = random.choice(lines)

if day == 6:
    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=email, password=password)
        connection.sendmail(from_addr=email, to_addrs="malakettabia@yahoo.com", msg="Subject:Motivational Quote \n\n" + random_quote)
        




