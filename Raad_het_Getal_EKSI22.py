#standaard python bibliotheek.
import os, sys, io
import M5
from M5 import *
import m5ui
import lvgl as lv
from hardware import Rotary
import random
import time

#globale variabelen
page0 = None
lblGok = None
lblHint = None
rotary = None
gok = None
geheim = None
poging = None
MAX_GETAL = None
MIN_GETAL = 1
niveau = None
keuze = None
NIVEAUS=[10,25,50]
NOTEN = {
    "C": 2093, "D": 2349, "E": 2637, "F": 2794,
    "G": 3136, "GS": 3322, "A": 3520, "B": 3951,
    "C2": 4186, "D2": 4699, "E2": 5274, "F2": 5588,
    "G2": 6272, "A2": 7040
}
KLEUREN= {
     "wit": 0xffffff, "zwart":0x000000, "rood": 0xff0000,
     "oranje": 0xff7f00,"geel": 0xffff00, "groen": 0x00ff00,
     "cyaan": 0x00ffff, "blauw": 0x0000ff, "paars": 0x8b00ff
}
verschil = None

def setup():
  #noem hier alle globale variabelen, zodat deze gebruikt kunnen worden in de setup functie.
  global page0, lblGok, lblHint, rotary, gok, geheim, poging, MAX_GETAL, MIN_GETAL, niveau, keuze, NIVEAUS, NOTEN, KLEUREN, verschil
  #iets wat standaard is voor de M5STACK DIAL.
  M5.begin()
  Widgets.setRotation(0)
  m5ui.init()
  
  #De achtergrond van het schermpje is wit.
  page0 = m5ui.M5Page(bg_c=0xffffff)
  #De namen van de labels, lblGok zie je al tekst 0 in het schermpje en lblHint zie je als tekst draai en druk in het schermpje.
  lblGok = m5ui.M5Label("1", x=103, y=92, text_c=0x000000, bg_c=0xffffff, bg_opa=0, font=lv.font_montserrat_48, parent=page0)
  lblHint = m5ui.M5Label(f"kies niveau 1-{len(NIVEAUS)}", x=40, y=150, text_c=0x000000, bg_c=0xffffff, bg_opa=0, font=lv.font_montserrat_24, parent=page0)
  #de waarde van het geheim wordt bepaald door de draaiknop en de waarde ligt tussen MIN_GETAL en MAX_GETAL.
  #gedefinieerd in globale variabelen.
  rotary = Rotary() 
  #pagina 0 wordt geladen op het scherm.
  page0.screen_load()
  #het aantal pogingen start bij 0.
  poging= 0
  #zodra het geheim is geraden, dus draaiknopwaarde, ofwel gok is gelijk aan geheim, dan wordt er een nieuw spel opgestart.
  #en nieuw spel moet aangeroepen worden voordat de speler het niveau van het spel kiest.
  niveau= 0
 
def kies_niveau():
  #noem hier alle globale variabelen, zodat deze gebruikt kunnen worden in de kies_niveau functie.
  global page0, lblGok, lblHint, rotary, gok, geheim, poging, MAX_GETAL, MIN_GETAL, niveau, keuze, NIVEAUS, NOTEN, KLEUREN, verschil
  #de keuze van het niveau ofwel het aantal draaien van de draaiknop vastzetten tussen 1 en het aanwezige aantal niveaus.
  keuze = rotary.get_rotary_value()
  if keuze < 1:
    keuze = 1
    rotary.set_rotary_value(1)
  elif keuze > len(NIVEAUS):
    keuze = len(NIVEAUS)
    rotary.set_rotary_value(len(NIVEAUS))
  #toon het gekozen niveau op het schermpje.
  lblGok.set_text(str(keuze))

   #klik op de knop voor de bevestiging van het niveau.
  if BtnA.wasClicked():
    Speaker.tone(NOTEN["G"], 100)   
    niveau = keuze
    #het gekozen niveau is eigenlijk 1 lager, omdat Python vanaf 0 begint te tellen.
    MAX_GETAL=NIVEAUS[niveau-1]
    #de functie nieuw spel wordt aangeroepen,ofwel een nieuw spel start nadat het niveau is gekozen.
    nieuw_spel()
    
def nieuw_spel():
    #noem hier alle globale variabelen, zodat deze gebruikt kunnen worden in de nieuw_spel functie.
    global page0, lblGok, lblHint, rotary, gok, geheim, poging, MAX_GETAL, MIN_GETAL, niveau, keuze, NIVEAUS, NOTEN, KLEUREN, verschil
    #het aantal pogingen start weer bij 0.
    poging = 0
    #er wordt een nieuw geheim getal gekozen.
    geheim = random.randint(MIN_GETAL, MAX_GETAL)
    #het geheime getal zie je in de shell.
    print(f"niveau: {niveau}, geheim: {geheim}")
    #de Gok tekst wordt weer 0, de hint tekst wordt weer draai en druk, de draaiknop wordt ook gereset.
    lblGok.set_text("0")
    lblHint.set_text("draai en druk")
    #De achtergrond wordt weer gereset naar wit en de kleur van de hinttext naar zwart gereset.
    #255 is volle kleur, 0 is doorzichtig, voor de hint text wordt de achtergrond doorzichtig, anders wit vlakje.
    page0.set_bg_color(KLEUREN["wit"], 255, 0)
    lblHint.set_text_color(KLEUREN["zwart"], 255, 0)
    rotary.reset_rotary_value()
    
def warm_koud():
    #noem hier alle globale variabelen, zodat deze gebruikt kunnen worden in de loop functie.
    global page0, lblGok, lblHint, rotary, gok, geheim, poging, MAX_GETAL, MIN_GETAL, niveau, keuze, NIVEAUS, NOTEN, KLEUREN, verschil
    verhouding = verschil / MAX_GETAL    
    #verschilt 25% of lager dan het maximum, heel warm.
    if verhouding <= 0.25:
        kleur = KLEUREN["rood"]
    #verschilt tussen 25-50% dan het maximum, warm.
    elif verhouding <= 0.50:
        kleur = KLEUREN["oranje"]
    #verschilt tussen 50-75% dan het maximum, koud.
    elif verhouding <= 0.75:
        kleur = KLEUREN["geel"]
    #verschilt hoger dan 75% dan het maximum, heel koud.
    else:
        kleur = KLEUREN["blauw"]     
    #geldt voor alle condities.    
    page0.set_bg_color(kleur, 255, 0)
    
def loop():
  #noem hier alle globale variabelen, zodat deze gebruikt kunnen worden in de loop functie.
  global page0, lblGok, lblHint, rotary, gok, geheim, poging, MAX_GETAL, MIN_GETAL, niveau, keuze, NIVEAUS, NOTEN, KLEUREN, verschil
  #M5STACK DIAL wordt bijgewerkt.
  M5.update()
  #als het niveau gelijk is aan 0, ofwel er is nog geen niveau gekozen, dan wordt de functie kies_niveau aangeroepen. 
  if niveau ==0:
     kies_niveau()
  #als het niveau (1-3) gekozen is, dan word er een nieuw spel gespeeld,
  #de functie nieuw_spel wordt namelijk aangeroepen in de functie kies_niveau.
  else:
    #gok krijgt de waarde van hoe vaak er is gedraaid aan de draaiknop.
    gok = rotary.get_rotary_value()
    #de draaiknop wordt vastgezet op 0, zodat er niet lager dan 0 gedraaid kan worden.
    if gok < 0:
       gok = 0
       rotary.set_rotary_value(0)
    #de draaiknop wordt vastgezet op MAX_GETAL, zodat er niet hoger dan het MAX_GETAL gedraaid kan worden.
    elif gok > MAX_GETAL:
         gok = MAX_GETAL
         rotary.set_rotary_value(MAX_GETAL)
    #de waarde van de gok, dus het aantal keren gedraaid aan de draaiknop, is zichtbaar op het schermpje.
    lblGok.set_text(str(gok))
         #eigenlijk is dit een controle stap om te checken of er op de knop geklikt is, zo ja dan wordt de functie hint_voor aangeroepen.
    if BtnA.wasClicked():
       Speaker.tone(NOTEN["B"], 100) 
       hint_voor()

def hint_voor():
  # noem hier alle globale variabelen, zodat deze gebruikt kunnen worden in de hint_voor functie.
  global page0, lblGok, lblHint, rotary, gok, geheim, poging, MAX_GETAL, MIN_GETAL, niveau, keuze, NIVEAUS, NOTEN, KLEUREN, verschil
  # als er niet gedraaid is en wel geklikt (=0), dan verschijnt de tekst draai 1-10/50/100 keer,
  # afhankelijk van het niveau op het schermpje.
  if gok < MIN_GETAL:
    lblHint.set_text(f"draai 1-{MAX_GETAL} keer")
  else:
    # als er wel gedraaid is en gedrukt , wordt dit als 1 poging geteld
    # en verschijnt de waarde van de gok en van het geheim in de shell.
    poging += 1
    print(f"gok: {gok}, geheim: {geheim}")
    # Het absolute verschil tussen het geheime getal en de gok wordt berekend.
    verschil = abs(geheim - gok)
    # roept de functie verhouding_verschil aan.
    warm_koud()
    # als de gok lager is dan het geheime getal, dan verschijnt de hint hoger op het schermpje en gecentreerd.
    if gok < geheim:
      lblHint.set_text("hoger")
      lblHint.set_pos(85, 150)
    # als de gok hoger is dan het geheime getal, dan verschijnt de hint lager op het schermpje en gecentreerd.
    elif gok > geheim:
      lblHint.set_text("lager")
      lblHint.set_pos(85, 150)
    else:
      # als de gok hetzelfde is als het geheime getal, dan verschijnt de tekst geraden op het schermpjeen gecentreerd.
      lblHint.set_text("geraden")
      lblHint.set_pos(70, 150)
      page0.set_bg_color(KLEUREN["groen"], 255, 0)
      M5.update()
      # pauze na klikgeluid.
      time.sleep(0.3)

      if niveau == 2:
        # Deel A1 - eerste regel
        melodie = [
            ("E2", 280, 0.31),
            ("B", 140, 0.16),
            ("C2", 140, 0.16),
            ("D2", 280, 0.31),
            ("C2", 140, 0.16),
            ("B", 140, 0.16),
            ("A", 280, 0.31),
            ("A", 140, 0.16),
            ("C2", 140, 0.16),
            ("E2", 280, 0.31),
            ("D2", 140, 0.16),
            ("C2", 140, 0.16),
            ("B", 420, 0.46),
            ("C2", 140, 0.16),
            ("D2", 280, 0.31),
            ("E2", 280, 0.31),
            ("C2", 280, 0.31),
            ("A", 280, 0.31),
            ("A", 450, 0.55),
        ]
      elif niveau == 3:
        # Deel A2 - tweede regel
        melodie = [
            ("D2", 280, 0.31),
            ("F2", 140, 0.16),
            ("A2", 280, 0.31),
            ("G2", 140, 0.16),
            ("F2", 140, 0.16),
            ("E2", 420, 0.46),
            ("C2", 140, 0.16),
            ("E2", 280, 0.31),
            ("D2", 140, 0.16),
            ("C2", 140, 0.16),
            ("B", 280, 0.31),
            ("B", 140, 0.16),
            ("C2", 140, 0.16),
            ("D2", 280, 0.31),
            ("E2", 280, 0.31),
            ("C2", 280, 0.31),
            ("A", 280, 0.31),
            ("A", 450, 0.55),
        ]
      else:
        # Deel B - tussenstuk
        melodie = [
            ("E", 560, 0.62),
            ("C2", 560, 0.62),
            ("D2", 560, 0.62),
            ("B", 560, 0.62),
            ("C2", 560, 0.62),
            ("A", 560, 0.62),
            ("GS", 560, 0.62),
            ("B", 420, 0.62),
            ("E", 560, 0.62),
            ("C2", 560, 0.62),
            ("D2", 560, 0.62),
            ("B", 560, 0.62),
            ("C2", 280, 0.31),
            ("E2", 280, 0.31),
            ("A2", 560, 0.62),
            ("GS", 900, 1.10),
        ]
      
      for noot, duur, pauze in melodie:
        Speaker.tone(NOTEN[noot], duur)
        time.sleep(pauze)        
      print(f"geraden in {poging} poging(en)!")
      time.sleep(1.5)
      niveau = 0
      #het spel wordt gereset, en als eerste moet er weer een niveau worden gekozen, deze start bij niveau 1.
      rotary.set_rotary_value(1)
      #en de tekst op het schermpje is weer 1 en kies niveau 1-3 en terug naar de oude centreerpositie.
      lblGok.set_text("1")
      lblHint.set_text(f"kies niveau 1-{len(NIVEAUS)}")
      lblHint.set_pos(40, 150)
      #De achtergrond wordt weer gereset naar wit en de kleur van de hinttext naar zwart gereset.
      page0.set_bg_color(KLEUREN["wit"], 255, 0)
      lblHint.set_text_color(KLEUREN["zwart"], 255, 0)
      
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

