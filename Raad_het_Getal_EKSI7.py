import os, sys, io
import M5
from M5 import *
import m5ui
import lvgl as lv
from hardware import Rotary


#variabelen
page0 = None
lblGok = None
lblHint = None
rotary = None
gok = None
geheim = None
poging = None
MAX_GETAL = 10
MIN_GETAL = 0

import random

def setup():
  global page0, lblGok, lblHint, rotary, gok, geheim, poging, MAX_GETAL, MIN_GETAL#noem hier alle variabelen.

  M5.begin()
  Widgets.setRotation(0)
  m5ui.init()
  page0 = m5ui.M5Page(bg_c=0xffffff)
  lblGok = m5ui.M5Label("0", x=103, y=92, text_c=0x000000, bg_c=0xffffff, bg_opa=0, font=lv.font_montserrat_48, parent=page0)
  lblHint = m5ui.M5Label("Draai en druk", x=71, y=145, text_c=0x000000, bg_c=0xffffff, bg_opa=0, font=lv.font_montserrat_12, parent=page0)

  rotary = Rotary()
  geheim = random.randint(1, MAX_GETAL)
  page0.screen_load()
  print(f"geheim: {geheim}")
  poging= 0

def loop():
  global page0, lblGok, lblHint, rotary, gok, geheim, poging, MAX_GETAL, MIN_GETAL #noem hier alle variabelen.
  M5.update()
  ruwe_gok = rotary.get_rotary_value()
  if ruwe_gok < MIN_GETAL:
     gok = MIN_GETAL
  elif ruwe_gok > MAX_GETAL:
       gok = MAX_GETAL
  else: gok = ruwe_gok
  
  lblGok.set_text(str(gok))
  
  if BtnA.wasClicked(): #als je op de knop hebt gedrukt:
    poging += 1
    print(f"gok: {gok}, geheim: {geheim}")    
    if gok < geheim:
      lblHint.set_text(str('Hoger'))#wanneer de gok lager is dan het geheime getal krijg je de melding hoger, 
    elif gok > geheim:
      lblHint.set_text(str('Lager'))#wanneer de gok hoger is dan het geheime getal je de melding lager 
    else:
      lblHint.set_text(str('Geraden'))#wanneer de gok gelijk is aan het geheime getal krijg je de melding geraden en een geluidje.
      Speaker.tone(880, 300)
      print (f"poging: {poging}")    
      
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

