import os
from datetime import date
from dotenv import load_dotenv

##waiting time for web automation
SLEEPY = 7 #increase if net is slow
#directory for storing resulting csv's
'''please note that the final csv MUST be saved'''
DIROFALL = "out"
#web automation variables 
procCateg = 'procCategory'
textToFindCateg = 'Information Technology Services'
gradeVar = 'Fourth'
englishBool = True #website language, default is Arabic
oneFile = True #store final file only, not the prescoring one

todayy = date.today().strftime("%d-%m-%Y")
#files
preScoring = f'tenderss_{todayy}.csv'           #prescoring fname, if oneFile is False
xfinalFileName = f"tendersScores_{todayy}.csv"  #scored file name, a must
#email details
xBody = "Please find the attached file to see today's tenders, and how relevant they are for Etijah!"
xSubject = "Today's Tenders for Etijah"
body = "Please find the attached file to see today's tenders, and how relevant they are for Etijah!"
xsender_email = "atikalazri@gmail.com"          #please change to yours
xrecipient_email = "atikalazri@gmail.com"       #please change to yours


#discard previously emailed tenders = True, to reduce cluttering
xdiscard_prev = False
#fname that stores last time prog runned, needed to discard prev  
xlatest = 'latest'
#email tenders that score above a certain threshold only, set to false to email all tenders 
xthresholdUse = False
xthresholdScore = 0.2

'''''''''''''''''''''''''''
I AM USING GMAIL APP PASS
PUT IT IN .ENV AND INSERT VARIABLE NAME
'''''''''''''''''''''''''''''''''
load_dotenv()
sender_password = os.getenv('VARNAME') 



###ADJUST AS NEEDED
positive_concepts = [
    "development of AI-powered systems",
    "machine learning models",
    "smart digital platforms",
    "intelligent automation solutions",
    "predictive analytics",
    "natural language processing",
    "AI-based chatbot development",
    "automated decision making",
    "data mining and analysis",
    "real-time monitoring systems",
    "development of intelligent dashboards",
    "robotic process automation",
    "AI-driven software solutions",
    "automated document processing",
    "data-driven insights",
    "AI-enabled platforms",
    "cloud-based AI services",
    "intelligent data systems",
    "AI project implementation",
    "computer vision systems",
    "custom machine learning development",
    "IoT-enabled smart monitoring",
    "automated anomaly detection",
    "smart city technology platform",
    "development of software bots",
    "enterprise automation software",
    "digital transformation solutions"
]
negative_concepts = [
    "renewal",
    "purchase of licenses",
    "license renewal",
    "installation services",
    "hardware procurement",
    "firewall upgrade",
    "cybersecurity maintenance",
    "IT infrastructure upgrade",
    "server upgrade",
    "network cabling",
    "printer purchase",
    "security patching",
    "antivirus software",
    "support contract",
    "data center cooling",
    "backup system upgrade",
    "technical support services",
    "router installation",
    "website maintenance",
    "hardware replacement"
]