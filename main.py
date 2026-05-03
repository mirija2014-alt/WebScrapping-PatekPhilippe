
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from fake_useragent import UserAgent
import time

options = Options()
options.add_experimental_option('useAutomationExtension', False)
options.add_experimental_option('excludeSwitches', ['enable-automation'])
options.add_experimental_option(
    'prefs', {'profile.managed_default_content_settings.media_stream': 2}
)
options.add_argument('--start-maximized')
options.add_argument('--disable-infobars')
#options.add_argument('--disable-extensions')
options.add_argument('--disable-dev-shm-usage')
options.add_argument('--no-sandbox')
options.add_argument('--window-size=1920,1200')
options.add_argument('--start-fullscreen')
options.add_argument('--mute-audio')
options.add_extension('./ublock.crx')
options.add_argument('--blink-settings=imagesEnabled=false')
options.add_argument('--disable-notifications')
options.add_argument(
    '--disable-features=PreloadMediaEngagementData,MediaEngagementBypassAutoplayPolicies'
)
options.add_argument('--autoplay-policy=user-required')
ua = UserAgent()
user_agent = ua.random
options.add_argument(f"user-agent={user_agent}")

monpilote = webdriver.Chrome(options=options)
print('Chrome démarré')
monpilote.get('https://www.patek.com/fr')

monbouton = WebDriverWait(monpilote, timeout=5).until(
    expected_conditions.element_to_be_clickable(
        (By.XPATH, '//*[@id="CybotCookiebotDialogBodyLevelButtonLevelOptinAllowAll"]')
    )
)
time.sleep(2)
monbouton.click()
print('Cookie cliqué')

monboutonMenu = WebDriverWait(monpilote,
timeout=5).until(expected_conditions.element_to_be_clickable((By.XPATH,'//*[@id="__next"]/div/header/div/div[1]/nav/button')))
monboutonMenu.click()
print('Menu cliqué')    

monboutonPdv = WebDriverWait(monpilote,
timeout=5).until(expected_conditions.element_to_be_clickable((By.XPATH,'//*[@id="radix-_R_bl6_"]/div[1]/div/div[2]/div[1]/ul/li[6]/a/div/span')))
monboutonPdv.click()
print('Pdv cliqué')   

monboutonListe = WebDriverWait(monpilote,
timeout=5).until(expected_conditions.element_to_be_clickable((By.XPATH,'//*[@id="content"]/section/div/div[2]/div[1]/div[1]/button')))
monboutonListe.click()
print('Liste cliqué')   

listLieu = WebDriverWait(monpilote, timeout=3).until(expected_conditions.presence_of_all_elements_located ((By.XPATH, '//*[@id="content"]/section/div/div[2]/div[1]/div[2]/ul/li[*]/button/div[1]/div/h3')))

listAdresse = WebDriverWait(monpilote, timeout=10).until(
    expected_conditions.presence_of_all_elements_located((
        By.XPATH, '//*[@id="content"]/section/div/div[2]/div[1]/div[2]/ul/li[*]/button/div[2]/p'
    )))

a = []
a.append(['Point de Vente', 'adresse'])

for i in range(len(listLieu)):
  lieu = listLieu[i].text
  adresse = listAdresse[i].text
  if lieu != "":
      r = [lieu, adresse]
      a.append(r)
      print(lieu, '-', adresse, '-')

print(a)

import csv
fichier = open( "patek.csv" , "w" )
écrivain = csv.writer( fichier , delimiter="," )
écrivain.writerows( a  )
fichier.close()

input("Presser ENTREE pour continuer...")