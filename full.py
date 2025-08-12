import pandas as pd
import os
import re
from datetime import date
from vars import *
from scrapeTenders import *
import torch
from sentence_transformers import SentenceTransformer, util
from scoring import *
from emailIt import *
 
def clear_existing_file(path): #jic ran it 2 many times
    if os.path.isfile(path):
        os.remove(path)

def tenders_to_csv(df, fname = preScoring):
    os.makedirs(DIROFALL, exist_ok=True)
    filename = fname
    print(filename)
    output_file = os.path.join(DIROFALL, filename)
    clear_existing_file(output_file)

    df.to_csv(output_file, index=False, encoding="utf-8-sig")
    print(f"saved {len(df)} tenders to {output_file}")

df = pd.DataFrame(scrape_tenders())
if df.empty:
    print("NOTHING NEW?")

if not oneFile:
    tenders_to_csv(df)

##########################################################################################

with open(f'{xlatest}.txt', 'r') as r:
    prevlatest = r.read()
    print('prev: ',prevlatest)

latestRun = customize(df, positive_concepts, negative_concepts, xfinalFileName)

with open(f'{xlatest}.txt', 'w') as r:
    r.write(latestRun)
    print('new:', latestRun)

##########################################################################################

emailResults(xsender_email, xrecipient_email, xSubject,xBody, prevlatest)