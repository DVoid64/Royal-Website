"""Erzeugt privat.html und gewerbe.html. Texte hier ändern, dann:
python3 flyer/build_html.py && node flyer/build.js
Design: dunkelblau/gold mit Rahmen (Richtung C), Text direkt (Richtung B).
"""
from pathlib import Path

PRIVAT = {
    "title": "Flyer Privatkunden",
    "h1": "Putzhilfe gesucht?",
    "lead": "Für Wohnung, Haus und Fenster in ganz Oberhausen. Einmalig oder jede Woche.",
    "photo": "../assets/img/photos/privathaushalte.webp",
    "steps": [
        "Sie schicken uns ein Foto per WhatsApp.",
        "Sie bekommen einen festen Preis.",
        "Wir kommen zum Termin und putzen.",
    ],
    "services_h": "Das machen wir für Sie",
    "services": [
        ("Wohnung und Haus", "einmalig oder regelmäßig"),
        ("Fenster", "innen, außen, mit Rahmen"),
        ("Treppenhaus", "im festen Turnus"),
        ("Umzug und Auszug", "übergabefertig"),
        ("Sofa und Teppich", "Tiefenreinigung"),
        ("Terrasse und Einfahrt", "mit Hochdruck"),
    ],
    "reasons": [
        ("Fester Preis vorher.", "Sie wissen, was es kostet, bevor wir anfangen."),
        ("Kein Vertrag.", "Einmal die Fenster oder jede Woche: Sie entscheiden."),
        ("Immer dieselben Gesichter.", "Bei uns putzen die Inhaber selbst."),
        ("Anfahrt kostenlos.", "Überall in Oberhausen."),
    ],
    "qr": "privat",
}
GEWERBE = {
    "title": "Flyer Gewerbe",
    "h1": "Reinigungsfirma<br>gesucht?",
    "lead": "Für Restaurants, Hotels, Büros, Praxen und Läden in Oberhausen. Regelmäßig oder einmalig.",
    "photo": "../assets/img/photos/bueroreinigung.webp",
    "steps": [
        "Sie schicken uns Fotos Ihrer Räume per WhatsApp.",
        "Sie bekommen ein festes Angebot.",
        "Wir reinigen zu Ihren Zeiten.",
    ],
    "services_h": "Das reinigen wir für Sie",
    "services": [
        ("Restaurants und Cafés", "Küche, Gastraum, WC"),
        ("Hotels und Pensionen", "Zimmer, Bäder, Flure"),
        ("Büros und Praxen", "Unterhaltsreinigung"),
        ("Läden", "Verkaufsraum, Schaufenster"),
        ("Fenster und Glas", "auch Glasfassaden"),
        ("Treppenhäuser", "für Hausverwaltungen"),
    ],
    "reasons": [
        ("Zu Ihren Zeiten.", "Vor der Öffnung, nach Feierabend oder am Ruhetag."),
        ("Festes Angebot vorher.", "Keine Stundenzettel, keine Überraschungen."),
        ("Kein Vertrag, keine Mindestgröße.", "Vom Schaufenster bis zur ganzen Etage."),
        ("Feste Ansprechpartner.", "Die Inhaber reinigen selbst und kennen Ihren Betrieb."),
    ],
    "qr": "gewerbe",
}


def page(d):
    steps = ''.join(f'<li><i>{i}</i><span>{s}</span></li>' for i, s in enumerate(d["steps"], 1))
    services = ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in d["services"])
    reasons = ''.join(f'<li><b>{a}</b> {b}</li>' for a, b in d["reasons"])
    return f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<title>{d["title"]} – Royal Clean Services AY</title>
<link rel="stylesheet" href="flyer.css">
</head>
<body>

<section class="page front">
  <div class="frame"></div>
  <img class="logo" src="../assets/img/logo-full-720.webp" alt="Royal Clean Services AY">
  <h1>{d["h1"]}<br><em>Wir kommen.</em></h1>
  <p class="lead">{d["lead"]}</p>
  <div class="arch" style="background-image:url('{d["photo"]}')"></div>
  <ol class="steps">{steps}</ol>
  <div class="call">
    <p>WhatsApp oder Anruf:</p>
    <b>0176 762 757 92</b>
    <small>Angebot kostenlos und unverbindlich</small>
  </div>
</section>

<section class="page back">
  <h2>{d["services_h"]}</h2>
  <ul class="services">{services}</ul>
  <h2>Warum Royal Clean</h2>
  <ul class="reasons">{reasons}</ul>
  <div class="contact">
    <div class="frame"></div>
    <p class="who">Wir sind <strong>Amir und Yasin</strong> und haben Royal Clean in Oberhausen gegründet. Bei uns erreichen Sie immer einen von uns direkt.</p>
    <div class="row">
      <img class="qr" src="qr-{d["qr"]}.svg" alt="QR-Code zu WhatsApp">
      <div>
        <p>Scannen und Foto per WhatsApp schicken oder anrufen:</p>
        <b>0176 762 757 92</b>
      </div>
    </div>
    <p class="ways">royalclean-ay.de · info@royalclean-ay.de</p>
    <p class="addr">Royal Clean Services AY GbR · Mülheimer Straße 128 · 46045 Oberhausen</p>
  </div>
</section>

</body>
</html>
'''


here = Path(__file__).parent
for name, d in (("privat", PRIVAT), ("gewerbe", GEWERBE)):
    (here / f"{name}.html").write_text(page(d), encoding="utf-8")
print("ok")
