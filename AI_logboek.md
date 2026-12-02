Let op! 
Niet alles staat erin wat ik mbv AI heb gebruikt, of de chronologische volgorde ontbreekt her en der. Omdat ik eerst grofweg aan het coderen was geslagen, voordat ik er erg in had.

-dubbele stringverwijzing veranderd naar enkele stringverwijzing.
-gok en geheim niet erkend als globale variabele in de loop functie.
-global in de loop functie met punt afgesloten, punt verwijderd.
-if else functies niet juist uitgelijnd.
-AttributeError: 1 van de globale variabelen in de functies loop en setup verkeerd gespeld.
-poging +=1 bij else gezet ipv direct onder if BtnA was clicked, dan tellen de pogingen pas achteraf en niet vooraf.
-Pogingen nog niet tussendoor geprint voor elke poging, alleen achteraf.
-gok> geheim en gok<geheim omgedraaid voor de tekst, zodat steeds onjuiste tekst, nu aangepast.
-Alleen geheim getal vastgezet tussen bereik en niet gok en draaiknop, nu wel aangepast.
-Loop in twee gedeeltes, hier een apart functie van gemaakt hint_voor.
-dubbele punt achter ELSE toegevoegd. 
-Schermwaarde neemt nu waarde MIN_GETAL aan ipv te starten bij 0, is aangepast.
-Geheime waarde blijft hetzelfde, nieuwe functie nieuw spel toegevoegd.
-geheim reset bij nieuw spel bevatte een typefout.
-M5 update toegevoegd aan else nieuwe spel, zodat alles reset.
-vertraging met tijd functie toegevoegd, zodat tekst geraden leesbaar is/blijft staan voordat er weer een nieuw spel wordt begonnen.
-tijd geïmporteerd boven aan de pagina.
-typefout 1 keer = gebruikt ipv ==, zodat het spel niet opnieuw startte.
-labels nieuw spel toegevoegd, zodat deze tekst opnieuw zichtbaar is, zoals bij de start van het spel.
-comments aangepast waar nodig.
-punt achter global variabelen verwijderd, na introductie nieuwe variabele niveau.
-tekst hint_voor aangepast van draai 1-10, naar draai 1- MAX_GETAL.
-geheim is random etc. En print geheim verwijderd uit de Setup.

-functie kies_niveau aangepast, zodat draaiknop vastgezet tussen 1 en 3 en het bereik van het gekozen niveau wordt vastgezet met een klik op de knop.
-if controle verwijderd uit Setup.
-functie kies_niveau versimpeld, MAX_GETAL = NIVEAUS [niveau-1].
-f toegevoegd aan print tekst niveau in functie loop.
-for lus toegevoegd aan geluid bij geraden.
-Noten aangepast, hogere frequentie, zodat duidelijker te horen op M5 dial.
-Achtergrondkleur van lblhint gereset bij nieuw spel.
-Achtergrondkleur wordt nu relatief bepaald, verhouding verschil tov van MAX-GETAL, zodat het universeel toepasbaar is.
-AChtergrondkleur, 3e argument mistte, 0 toegevoegd steeds.
-pauze toegevoegd na het klikgeluid van het klikken op de knop in de functie hint voor.
-leuke melodie opgezocht voor als het geraden is.


