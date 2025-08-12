from selenium import webdriver
from selenium.webdriver.chrome.options import Options #download chrome driver matching ur version and add it to PATH
#https://sites.google.com/chromium.org/driver/getting-started
from bs4 import BeautifulSoup
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains
from vars import *
import time
import pandas as pd
import re
import os


'''


'''


endOfT = ['«First','«Previous','Page','of','Next»'] 

def pagentationSkip(cols):
    for i in range(7):
        if cols[i].text.strip() in endOfT:
            return True
    return False

def extract_full_text_from_td(td): 
    try:
        hidden_input = td.find('input', {'type': 'hidden'})
        if hidden_input and hidden_input.has_attr('value'):
            full_text = hidden_input['value'].strip()
            if full_text:
                return full_text
        tooltip = td.get("onmouseover", "")
        match = re.search(r"Tip\('(.+?)'\)", tooltip)
        if match:
            return match.group(1).strip()
        # Last fallback: visible text
        return td.text.strip()
    except Exception as e:
        return td.text.strip()


def scrape_tenders():
    options = Options()
    options.headless = True  
    options.add_argument("--window-size=1920,1080")  
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=options)
    driver.get("https://etendering.tenderboard.gov.om/product/publicDash?viewFlag=NewTenders")

    if englishBool:
        WebDriverWait(driver, 20).until(
            EC.presence_of_element_located((By.XPATH, '//table')) #full load then change lang
        )
        #click En icon
        try:
            english_icon = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, '//*[@id="eng"]/img'))
            )
            english_icon.click()
        except Exception as e:
            print("cant change lang")
    time.sleep(SLEEPY)

    #select procurement category
    try:
        proc_select = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, procCateg)))
        proc_select.find_element(By.XPATH, f".//option[contains(text(), '{textToFindCateg}')]").click()
        time.sleep(SLEEPY/2)  #wait for subcategory loading
    except Exception as e:
        print("Could not select procurement category:", e)

    #select tender grade
    try:
        grade_select = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'tenderGrade')))
        grade_select.find_element(By.XPATH, f".//option[contains(text(), '{gradeVar}')]").click()
        time.sleep(SLEEPY/2)
    except Exception as e:
        print("Could not select tender grade:", e)

    # Click the Search button and wait for table to reload
    try:
        old_table = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, '//table'))
        )
        search_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, '/html/body/form/div[2]/div[3]/input[1]'))
        )
        search_button.click()

        #table goes staneless
        WebDriverWait(driver, 15).until(EC.staleness_of(old_table))
        #table appears again
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, '//table'))
        )
        # print("Search applied and table reloaded.")
    except Exception as e:
        print("Failed to apply search and wait for table:", e)

    # Wait explicitly for the tooltip to be populated in any of the rows
    # this is because most cells appear as ... until mouseover, is there is a better way to do it?
    try:
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, '//td[@onmouseover]'))
        )
        print("Tooltips loaded.")
    except:
        print("Warning: Tooltip content not detected in time.")

    table = WebDriverWait(driver, 15).until(
    EC.presence_of_element_located((By.XPATH, '//table'))
    )

    #get updated HTML and parse with soup
    soup = BeautifulSoup(driver.page_source, 'html.parser')
    driver.quit()
    tenders = []
    #table rows
    #edit this later to get more info of each row if needed (like clicking the search button and extracting that info? needed?)
    rows = soup.find_all('tr')[1:]  # skip header
    for row in rows:
        cols = row.find_all('td')
        
        if len(cols) >= 7:
            if pagentationSkip(cols):
                continue
            rowData = {
                "Tender No":     extract_full_text_from_td(cols[1]).strip(),
                "Title":         extract_full_text_from_td(cols[2]).strip(),
                "Organization":  extract_full_text_from_td(cols[3]).strip(),
                "Grade":         extract_full_text_from_td(cols[4]).strip(),
                "Tender Type":   extract_full_text_from_td(cols[5]).strip(),
                "Date":          extract_full_text_from_td(cols[6]).strip(),
                }
            if 'Direct Award' not in rowData["Tender Type"]:
                tenders.append(rowData) 
    tenders = pd.DataFrame(tenders)
    tenders = split_dates(tenders)
          

    return tenders
            


def split_dates(tenders):
    ### Sales EndDate:21-07-2025-Bid Closing Date:28-07-2025
    for x in tenders['Date']:
    # Split right BEFORE "Bid Closing Date"
        parts = re.split(r"(?=Bid Closing Date)", x)
        for i in parts:
            col, d = i.split(':')
            tenders[col] = d.strip('-')
    return tenders

# print(scrape_tenders().to_string())







