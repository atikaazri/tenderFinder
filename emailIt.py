from vars import *
import pandas as pd

# code source: https://medium.com/@abdullahzulfiqar653/sending-emails-with-attachments-using-python-32b908909d73
# smtplib provides functionality to send emails using SMTP.
import smtplib
# MIMEMultipart send emails with both text content and attachments.
from email.mime.multipart import MIMEMultipart
# MIMEText for creating body of the email message.
from email.mime.text import MIMEText
# MIMEApplication attaching application-specific data (like CSV files) to email messages.
from email.mime.application import MIMEApplication


###discard tenders that were previously emailed to you
def latest_discard(latestFname, newTenders):
    with open(f"{xlatest}.txt", "r", encoding='utf-8') as f:

        key_columns = ['Tender No', 'Title', 'Organization']
        latest = f.read()
        prev_tenders = pd.read_csv(latest)
        prev_tenders.drop(columns=['Score'], inplace=True) 
        
        merged = newTenders.merge(prev_tenders[key_columns], how='left', indicator=True)
        #print(merged)
        new_only = merged[merged['_merge'] == 'left_only']
        new_only = new_only.drop(columns=['_merge'])
        return new_only
  

def emailResults(sender_email, recipient_email, subject, body, latestxx):
    filename = xfinalFileName
    smtp_server = 'smtp.gmail.com'
    smtp_port = 465
    path_to_file = os.path.join(DIROFALL, filename)

    # Read the new tenders
    newTenders = pd.read_csv(path_to_file)

    # Apply the filtering if requested
    if xdiscard_prev:
        tenders = latest_discard(latestxx, newTenders)
    else:
        tenders = newTenders
    
    # Convert tenders DataFrame (filtered ones) to CSV in-memory
    csv_bytes = tenders.to_csv(index=False).encode()

    # Create the email
    message = MIMEMultipart()
    message['Subject'] = subject
    message['From'] = sender_email
    message['To'] = recipient_email
    body_part = MIMEText(body)
    message.attach(body_part)

    #if not xdiscard_prev:
        # Attach original file
        #with open(path_to_file, 'rb') as file:
        #    message.attach(MIMEApplication(file.read(), Name="today's_tenders.csv"))



    ###############note that this might be empty sometimes, is it okay? or do you want me to stop emailing if it is?
    # Attach filtered DataFrame (new tenders only)
    message.attach(MIMEApplication(csv_bytes, Name="new_tenders.csv"))

    # Send email
    with smtplib.SMTP_SSL(smtp_server, smtp_port) as server:
        server.login(sender_email, sender_password)
        server.sendmail(sender_email, recipient_email, message.as_string())