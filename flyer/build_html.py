"""Erzeugt privat.html und gewerbe.html. Texte hier ändern, dann:
python3 flyer/build_html.py && node flyer/build.js
Design: hell, Königsblau, große Schrift (Richtung B) mit Royal-Details (Goldrahmen, Logo, Bogenfoto).
Psychologie: Suchfrage als Haken, bekannter Ärger, Gegenmittel, kleiner erster Schritt,
kein Risiko (kostenlos, kein Vertrag), echte Namen, ehrliche Knappheit (neu, freie Termine).
"""
from pathlib import Path

PRIVAT = {
    "title": "Flyer Privatkunden",
    "h1": "Putzhilfe<br>gesucht?",
    "h1_size": "31pt",
    "lead": "Für Wohnung, Haus und Fenster in ganz Oberhausen. Einmalig oder jede Woche.",
    "pains": [
        "Die Putzkraft sagt schon wieder kurzfristig ab.",
        "Jedes Mal steht jemand Fremdes in der Wohnung.",
        "Am Ende kostet es mehr als besprochen.",
    ],
    "answer": "Bei uns kommen die Inhaber selbst. Zum festen Preis, den Sie vorher kennen.",
    "steps": [
        ("Foto per WhatsApp schicken.", "Dauert eine Minute."),
        ("Festen Preis bekommen.", "Kostenlos und unverbindlich."),
        ("Termin aussuchen.", "Wir kommen und putzen."),
    ],
    "photo": "../assets/img/photos/privathaushalte.webp",
    "services_h": "Das machen wir für Sie",
    "services": ["Wohnung und Haus", "Fenster mit Rahmen", "Treppenhaus", "Umzug und Auszug",
                 "Sofa und Teppich", "Terrasse und Einfahrt"],
    "compare_h": "Ärger, den Sie bei uns nicht haben",
    "compare": [
        ("Ständig neue Gesichter", "Immer Amir oder Yasin"),
        ("Preis erst auf der Rechnung", "Fester Preis vorher, schriftlich"),
        ("Vertrag über Monate", "Kein Vertrag, einmal reicht"),
        ("Niemand erreichbar", "Sie schreiben direkt uns"),
        ("Anfahrt kostet extra", "In Oberhausen kostenlos"),
    ],
    "new": "Wir sind neu in Oberhausen. Deshalb haben wir noch freie Termine und übernehmen auch kleine Aufträge, zum Beispiel nur ein paar Fenster.",
    "qr": "privat",
    "cls": " roomy",
}
GEWERBE = {
    "title": "Flyer Gewerbe",
    "h1": "Reinigungsfirma<br>gesucht?",
    "h1_size": "27pt",
    "lead": "Für Restaurants, Hotels, Büros, Praxen und Läden in Oberhausen. Auch nur die Fenster.",
    "pains": [
        "Die Reinigung kommt, wann sie will, nicht wann es passt.",
        "Jede Woche neues Personal, das Ihren Betrieb nicht kennt.",
        "Für jede Kleinigkeit müssen Sie hinterhertelefonieren.",
    ],
    "answer": "Bei uns reinigen die Inhaber selbst. Zu Ihren Zeiten, mit festem Ansprechpartner.",
    "steps": [
        ("Fotos Ihrer Räume schicken.", "Per WhatsApp, dauert zwei Minuten."),
        ("Festes Angebot bekommen.", "Kostenlos und unverbindlich."),
        ("Wir reinigen zu Ihren Zeiten.", "Auch nach Feierabend oder am Ruhetag."),
    ],
    "photo": "../assets/img/photos/bueroreinigung.webp",
    "services_h": "Das reinigen wir für Sie",
    "services": ["Restaurants und Cafés", "Hotels und Pensionen", "Büros und Praxen", "Läden und Schaufenster",
                 "Fenster und Glas", "Treppenhäuser"],
    "compare_h": "Ärger, den Sie bei uns nicht haben",
    "compare": [
        ("Putzen mitten im Betrieb", "Vor der Öffnung oder nach Feierabend"),
        ("Wechselndes Personal", "Feste Ansprechpartner"),
        ("Abrechnung nach Stundenzettel", "Festes Angebot vorher"),
        ("Lange Laufzeit, Mindestgröße", "Kein Vertrag, keine Mindestgröße"),
        ("Niemand erreichbar", "Sie schreiben direkt den Inhabern"),
    ],
    "new": "Wir sind neu in Oberhausen und haben noch Kapazität. Auch kleine Aufträge übernehmen wir gern, zum Beispiel nur das Schaufenster.",
    "qr": "gewerbe",
    "cls": "",
}

X = '<svg viewBox="0 0 16 16"><path d="M4 4l8 8M12 4l-8 8" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" fill="none"/></svg>'
OK = '<svg viewBox="0 0 16 16"><path d="M3.5 8.5l3 3 6-7" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>'


def page(d):
    pains = ''.join(f'<li>{X}<span>„{p}“</span></li>' for p in d["pains"])
    steps = ''.join(f'<li><i>{i}</i><p><b>{a}</b> {b}</p></li>' for i, (a, b) in enumerate(d["steps"], 1))
    services = ''.join(f'<li>{OK}{s}</li>' for s in d["services"])
    compare = ''.join(f'<li><s>{a}</s><b>{b}</b></li>' for a, b in d["compare"])
    return f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<title>{d["title"]} – Royal Clean Services AY</title>
<link rel="stylesheet" href="flyer.css">
</head>
<body>

<section class="page front{d["cls"]}">
  <div class="frame"></div>
  <header class="brand">
    <span class="badge"><img src="../assets/img/logo-full-720.webp" alt=""></span>
    <p><strong>Royal Clean Services</strong><br>Reinigungsfirma aus Oberhausen</p>
  </header>
  <h1 style="font-size:{d["h1_size"]}">{d["h1"]}<br><em>Wir kommen.</em></h1>
  <p class="lead">{d["lead"]}</p>
  <div class="pain">
    <h2>Kennen Sie das?</h2>
    <ul>{pains}</ul>
    <p class="answer">{d["answer"]}</p>
  </div>
  <ol class="steps">{steps}</ol>
  <div class="call">
    <p>WhatsApp oder Anruf</p>
    <b>0176 762 757 92</b>
  </div>
</section>

<section class="page back{d["cls"]}">
  <div class="frame"></div>
  <div class="top">
    <div class="arch" style="background-image:url('{d["photo"]}')"></div>
    <div>
      <h2>{d["services_h"]}</h2>
      <ul class="services">{services}</ul>
    </div>
  </div>
  <h2 class="h-compare">{d["compare_h"]}</h2>
  <ul class="compare">{compare}</ul>
  <p class="new">{d["new"]}</p>
  <div class="contact">
    <img class="qr" src="qr-{d["qr"]}.svg" alt="QR-Code zu WhatsApp">
    <div>
      <p>QR-Code scannen und Foto schicken. Oder anrufen:</p>
      <b>0176 762 757 92</b>
      <small>royalclean-ay.de · info@royalclean-ay.de</small>
    </div>
  </div>
  <p class="addr">Royal Clean Services AY GbR · Amir Hussain Rajabi und Yasin Yilmaz<br>Mülheimer Straße 128 · 46045 Oberhausen</p>
</section>

</body>
</html>
'''


here = Path(__file__).parent
for name, d in (("privat", PRIVAT), ("gewerbe", GEWERBE)):
    (here / f"{name}.html").write_text(page(d), encoding="utf-8")
print("ok")
