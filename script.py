# Min Løsning til Prosjektoppgaven

# Importerer slik jeg pleier, siden jeg ikke har sammarbeidspartnere
import numpy as n
import pandas as p
import math as m
import matplotlib.pyplot as pyp

# Del a)
# Leser av data fra support_uke_24.xlsx og lagre av hver kolonne i variabler

data = p.read_excel("support_uke_24.xlsx") # Leser fra fil (i samme mappe)
u_dag = n.array(data["Ukedag"]) # Fra kolonne 1
kl_slett = n.array(data["Klokkeslett"]) # Fra kolonne 2
varighet = n.array(data["Varighet"]) # Fra kolonne 3
score = n.array(data["Tilfredshet"]) # Fra kolonne 4

# Del b)
# Finner antall henvendelser og visualiserer de i søylediagram

per_u_dag = n.array([0, 0, 0, 0, 0])
mulige_dager = ["mandag", "tirsdag", "onsdag", "torsdag", "fredag"]

for dag in u_dag:    
    dag = dag.strip() # Fjerner eventuelle whitespace før og etter.
    dag = dag.lower() # Gjør alle strings til lowercase 
    
    # Hvis dag er gyldig, øk antall for dagens index i per_u_dag
    if dag in mulige_dager:
        per_u_dag[mulige_dager.index(dag)] += 1

# Lager nytt figurobjekt, og gir vinduet en tittel
figur = pyp.figure()
figur.canvas.manager.set_window_title("Del b)")

# Lager et stolpediagram som viser antall henvendelser per dag
pyp.bar(mulige_dager, per_u_dag) 
pyp.xlabel("Dager")
pyp.ylabel("Antall henvendelser")
pyp.title(
    "Visualisering av antall henvendelser per dag\n"
    f"Totalt: {per_u_dag.sum()}"
)

pyp.show() # Viser stolpediagrammet til brukeren

# Del c)
# Finner korteste og lengste samtaletid og skriver resultatet til skjerm

# Går gjennom hver samtalevarighet og konverterer hver til minutter 
# Antar at varighet har "HH:MM:SS" som format
varighet_i_min = []
for t in varighet:
    t_split = t.split(":")
    timer = int(t_split[0])
    minutter = int(t_split[1])
    sekunder = int(t_split[2])
    min_totalt = timer * 60 + minutter + sekunder / 60
    varighet_i_min.append(min_totalt)

# Finner korteste og lengste samtale
minste_samtale_tid = min(varighet_i_min) # Korteste tid
lengste_samtale_tid = max(varighet_i_min) # Lengste tid

# Konventer minutter (er i float) til hele minutter og sekunder
def min_til_min_og_sek(minutter):
    rest_min, hele_min = m.modf(minutter)

    sekunder = round(rest_min * 60)
    minutter = round(hele_min)

    # Beskytter mot at sekunder = 60
    if (sekunder == 60):
        sekunder = 0
        minutter += 1

    return [minutter, sekunder]

minste = min_til_min_og_sek(minste_samtale_tid)
lengste = min_til_min_og_sek(lengste_samtale_tid)

# Skriver til skjerm
print(
    f"Del c): Minste samtaletid for uke 24: {minste[0]} minutter og "
    f"{minste[1]} sekunder. Lengste samtaletid for uke 24: "
    f"{lengste[0]} minutter og {lengste[1]} sekunder\n"
    )

# Del d)
# Finner gjennomsnittlig samtaletid for alle henvendelser i uke 24

# Går gjennom alle tidsverdier (antar HH:MM:SS) i varighet
# Konverterer dem til minutter og legger det til total_tid_i_min
total_tid_i_min = 0
for tid in varighet:
    tid = tid.split(":")
    tid = [int(tall) for tall in tid]

    timer = tid[0]
    minutter = tid[1]
    sekunder = tid[2]

    # Konverterer timer og sekunder til minutter
    timer_som_min = timer * 60
    sekunder_som_min = sekunder / 60

    # Legger sammen alle minuttene
    min_totalt_i_tid = timer_som_min + minutter + sekunder_som_min
    total_tid_i_min += min_totalt_i_tid

snitt_tid_i_min = (total_tid_i_min / len(varighet))

rest_min, hele_min = m.modf(snitt_tid_i_min)
print(
    f"Del d): Gjennomsnittlig samtaletid: {int(hele_min)} minutter "
    f"og {round(rest_min * 60)} sekunder."
    )

# Del e)
# Teller antall henvendelser i hvert tidsrom 
# og visualiserer resultatet i et kakediagram

antall_mellom_8_og_10 = 0
antall_mellom_10_og_12 = 0
antall_mellom_12_og_14 = 0
antall_mellom_14_og_16 = 0

# Går igjennom kl_slett og øker aktuell variabel basert på tidspunktet
for k in kl_slett:
    time = int(k.split(":")[0]) # Leser av kun time, ikke min og sek

    if 8 == time or time == 9: # Mellom 0800 og 0959
        antall_mellom_8_og_10 += 1
    elif 10 == time or time == 11: # Mellom 1000 og 1159
        antall_mellom_10_og_12 += 1
    elif 12 == time or time == 13: # Mellom 1200 og 1359
        antall_mellom_12_og_14 += 1
    elif time == 14 or time == 15: # Mellom 1400 og 1559
        antall_mellom_14_og_16 += 1

merkelapper = ["08-10", "10-12", "12-14", "14-16"]
antall_per_tidsrom = [
    antall_mellom_8_og_10,
    antall_mellom_10_og_12,
    antall_mellom_12_og_14,
    antall_mellom_14_og_16
]

# Konverterer sektoren sin prosentandel til tall
def prosent_til_antall(verdi):
    antall = int(round(verdi * (len(kl_slett) / 100)))
    return f"{antall}"

# Lager nytt figurobjekt, og gir vinduet en tittel
figur = pyp.figure()
figur.canvas.manager.set_window_title("Del e)")

# Lager kakediagram for hvert tidsrom og viser antall inne i sektorene, 
# med en tittel som inkluderer total antall henvendelser 
pyp.pie(antall_per_tidsrom, labels=merkelapper, autopct=prosent_til_antall)
pyp.title(f"Antall henvendelser mottatt i uke 24 (Totalt: {len(kl_slett)})")
pyp.show() # Viser kakediagrammet til brukeren

# Del f)
# Regner ut NPS for uke 24 og skriver til skjerm

# Fjerner samtaler uten tilbakemelding, NaN => tilbakemelding ikke gitt
temp = n.array([])
for s in score:
    if (not n.isnan(s)):
        temp = n.append(temp, s)
score = temp

# Regner ut NPS med de gjenværende samtalene
antall_positive = n.sum(score >= 9)
antall_negative = n.sum(score <= 6)
totalt = len(score)

if totalt == 0:
    print("Del f): Null scorer gitt, beregning av NPS er umulig.")
else:
    nps = (antall_positive / totalt) - (antall_negative / totalt)
    nps *= 100
    nps = round(nps)
    print(f"Del f): Supportavdelings NPS for uke 24: {nps}")
