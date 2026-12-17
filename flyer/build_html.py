"""Erzeugt privat.html und gewerbe.html. Texte und Preise hier ändern, dann:
python3 flyer/build_html.py && node flyer/build.js
"""
from pathlib import Path

PRIVAT = {
    "title": "Flyer Privatkunden",
    "photo": "img/wisch-privat.jpg",
    "h1": "Wir machen Ihr Zuhause sauber.",
    "sub": "Reinigungsfirma aus Oberhausen. Festpreis vorher, kein Vertrag, Anfahrt in Oberhausen kostenlos.",
    "highlights": [("29 €", "pro Stunde Wohnungs­reinigung"), ("ab 6 €", "pro Fenster, innen und außen"), ("ab 79 €", "Sofa-Tiefen­reinigung")],
    "tax": "Alle Preise inkl. 19 % MwSt.",
    "list": [
        ("Wohnung und Haus", "regelmäßig oder einmalig, ab 2 Stunden", "29 €", "pro Stunde"),
        ("Fenster putzen", "innen und außen, mit Rahmen", "ab 6 €", "pro Fenster"),
        ("Sofa-Tiefenreinigung", "3-Sitzer, mit Sprühextraktion", "ab 79 €", ""),
        ("Teppich reinigen", "auch Läufer und Auslegware", "ab 5 €", "pro m²"),
        ("Treppenhaus", "fegen und wischen, alle Etagen", "ab 29 €", "pro Reinigung"),
        ("Umzugs- und Endreinigung", "besenrein oder übergabefertig", "ab 3 €", "pro m²"),
    ],
    "steps": ["Anrufen oder ein Foto per WhatsApp schicken.", "Sie bekommen einen Festpreis, innerhalb von 24 Stunden.", "Wir kommen zu Ihrem Wunschtermin und putzen."],
    "who": "Wir sind Amir und Yasin. Wir putzen selbst, Sie haben immer uns am Telefon.",
    "qr": "privat",
}
GEWERBE = {
    "title": "Flyer Gewerbe",
    "photo": "img/wisch-gewerbe.jpg",
    "h1": "Wir machen Ihren Betrieb sauber.",
    "sub": "Für Restaurants, Hotels, Büros, Praxen und Läden in Oberhausen. Vor Öffnung oder nach Feierabend, ohne Vertrag.",
    "highlights": [("ab 27 €", "pro Stunde Büro und Praxis"), ("ab 2,50 €", "pro m² Glas und Schaufenster"), ("ab 15 €", "pro Hotelzimmer")],
    "tax": "Alle Preise zzgl. 19 % MwSt.",
    "list": [
        ("Büro und Praxis", "Unterhaltsreinigung, täglich oder wöchentlich", "ab 27 €", "pro Stunde"),
        ("Fenster und Schaufenster", "Glas, Rahmen, Eingangstüren", "ab 2,50 €", "pro m² Glas"),
        ("Gastro-Küche", "Grundreinigung inkl. Geräte außen", "ab 149 €", ""),
        ("Hotel und Pension", "Zimmer und Bad, Bettwäsche wechseln", "ab 15 €", "pro Zimmer"),
        ("Treppenhaus", "für Hausverwaltungen, auch im Turnus", "ab 25 €", "pro Reinigung"),
        ("Grund- und Bauendreinigung", "Böden, Sanitär, nach Umbau", "ab 2,50 €", "pro m²"),
    ],
    "steps": ["Anrufen oder Fotos per WhatsApp schicken, gern auch Besichtigung.", "Sie bekommen einen Festpreis, innerhalb von 24 Stunden.", "Wir reinigen zu Ihren Zeiten, einmalig oder regelmäßig."],
    "who": "Wir sind Amir und Yasin. Wir reinigen selbst und sind Ihre festen Ansprechpartner.",
    "qr": "gewerbe",
}


def page(d):
    hl = ''.join(f'<div><b>{p}</b><span>{t}</span></div>' for p, t in d["highlights"])
    rows = ''.join(f'<tr><td class="n">{n}<small>{s}</small></td><td class="p">{p}<small>{u}</small></td></tr>' for n, s, p, u in d["list"])
    rows += '<tr class="free"><td class="n">Anfahrt in Oberhausen<small>keine Kilometer, keine Pauschale</small></td><td class="p">kostenlos</td></tr>'
    steps = ''.join(f'<li>{s}</li>' for s in d["steps"])
    return f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<title>{d["title"]} – Royal Clean Services AY</title>
<link rel="stylesheet" href="flyer.css">
</head>
<body>

<section class="page front">
  <div class="photo" style="background-image:url('{d["photo"]}')"></div>
  <div class="brand"><img src="../assets/img/logo-full-720.webp" alt="Royal Clean Services AY"></div>
  <div class="text">
    <h1>{d["h1"]}</h1>
    <p class="sub">{d["sub"]}</p>
    <div class="prices">{hl}</div>
  </div>
  <div class="call"><span>Anrufen oder WhatsApp</span><strong>0176 76275792</strong></div>
</section>

<section class="page back">
  <div class="head"><h2>Unsere Preise</h2><p>{d["tax"]}<br>Festpreis vor jedem Auftrag.</p></div>
  <table class="list"><tbody>{rows}</tbody></table>
  <h3>So einfach geht’s</h3>
  <ol class="steps">{steps}</ol>
  <div class="contact">
    <div class="qr"><img src="qr-{d["qr"]}.svg" alt="QR-Code: WhatsApp an Royal Clean"></div>
    <div>
      <p class="who"><b>Royal Clean Services AY</b>{d["who"]}</p>
      <p class="tel">0176 76275792</p>
      <p class="web">WhatsApp, Anruf oder royalclean-ay.de</p>
    </div>
    <p class="addr">Royal Clean Services AY GbR · Mülheimer Straße 128 · 46045 Oberhausen</p>
  </div>
</section>

</body>
</html>
'''


here = Path(__file__).parent
(here / "privat.html").write_text(page(PRIVAT))
(here / "gewerbe.html").write_text(page(GEWERBE))
