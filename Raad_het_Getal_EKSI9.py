import os, sys, io
import M5
from M5 import *
import m5ui
import lvgl as lv
from hardware import Rotary


# globale variabelen
page0 = None
lblGok = None
lblHint = None
rotary = None
gok = None
geheim = None
poging = None
MAX_GETAL = 10
MIN_GETAL = 1

import random
import time

def setup():
  #noem hier alle globale variabelen, zodat deze gebruikt kunnen worden in de setup functie.
  global page0, lblGok, lblHint, rotary, gok, geheim, poging, MAX_GETAL, MIN_GETAL
  #iets wat standaard is voor de M5STACK DIAL.
  M5.begin()
  Widgets.setRotation(0)
  m5ui.init()
  
  #De achtergrond van het schermpje is wit.
  page0 = m5ui.M5Page(bg_c=0xffffff)
  #De namen van de labels, lblGok zie je al tekst 0 in het schermpje en lblHint zie je als tekst draai en druk in het schermpje.
  lblGok = m5ui.M5Label("0", x=103, y=92, text_c=0x000000, bg_c=0xffffff, bg_opa=0, font=lv.font_montserrat_48, parent=page0)
  lblHint = m5ui.M5Label("draai en druk", x=40, y=150, text_c=0x000000, bg_c=0xffffff, bg_opa=0, font=lv.font_montserrat_24, parent=page0)
  #de waarde van het geheim wordt bepaald door de draaiknop en de waarde ligt tussen MIN_GETAL en MAX_GETAL.
  #zoals gedefinieerd in globale variabelen.
  rotary = Rotary() 
  geheim = random.randint(MIN_GETAL, MAX_GETAL)
  #het geheime getal zie je in de shell.
  print(f"geheim: {geheim}")
  #pagina 0 wordt geladen op het schermpje.
  page0.screen_load()
  #het aantal pogingen start bij 0.
  poging= 0

    
def loop():
  #noem hier alle globale variabelen, zodat deze gebruikt kunnen worden in de loop functie.
  global page0, lblGok, lblHint, rotary, gok, geheim, poging, MAX_GETAL, MIN_GETAL
  #M5STACK DIAL wordt bijgewerkt.
  M5.update()
  gok = rotary.get_rotary_value()
  lblGok.set_text(str(gok))
  if BtnA.wasClicked():
     hint_voor()
               
def hint_voor():
  #noem hier alle globale variabelen, zodat deze gebruikt kunnen worden in de hint_voor functie. 
  global page0, lblGok, lblHint, rotary, gok, geheim, poging, MAX_GETAL, MIN_GETAL
  if gok < geheim:
     lblHint.set_text("hoger")
  elif gok > geheim:
      lblHint.set_text("lager") 
  else:
      lblHint.set_text("geraden")
      Speaker.tone(880, 300)
      print(f"geraden in {poging} poging(en)!")
      poging += 1
      print(f"gok: {gok}, geheim: {geheim}")
      
#start met setup functie en daarna steeds de loop functie.      
if __name__ == '__main__':
  try:
    setup()
    while True:
      loop()
  except (Exception, KeyboardInterrupt) as e:
    try:
      m5ui.deinit()
      from utility import print_error_msg
      print_error_msg(e)
    except ImportError:
      print("please update to latest firmware")

