"""Erzeugt privat.html und gewerbe.html. Texte hier ändern, dann:
python3 flyer/build_html.py && node flyer/build.js
Bilder neu erzeugen: python3 flyer/make_photos.py
"""
from pathlib import Path

PRIVAT = {
    "title": "Flyer Privatkunden",
    "tag": "Reinigungsfirma<br>aus Oberhausen",
    "h1": "Foto schicken.<br>Festpreis bekommen.",
    "sub": "Zeigen Sie uns per WhatsApp, was sauber werden soll. Sie bekommen innerhalb von 24&nbsp;Stunden einen festen Preis. Kostenlos und unverbindlich.",
    "chat_photo": "img/foto-fenster-dreckig.jpg",
    "chat_q": "Hallo! Was kostet es, alle Fenster zu putzen? Innen und außen, 9 Stück.",
    "chat_a": "Danke für das Foto! Ihren Festpreis schicken wir Ihnen heute noch. Passt Ihnen nächste Woche?",
    "services_h": "Das machen wir für Sie",
    "services": [
        ("Wohnung und Haus", "regelmäßig oder einmalig"),
        ("Fenster", "innen, außen, mit Rahmen"),
        ("Sofa und Teppich", "Tiefenreinigung"),
        ("Treppenhaus", "im festen Turnus"),
        ("Umzug und Auszug", "übergabefertig"),
        ("Terrasse und Einfahrt", "mit Hochdruck"),
    ],
    "reasons": [
        ("Sie kennen den Preis vorher.", "Wir nennen einen Festpreis, bevor wir anfangen."),
        ("Kein Vertrag.", "Einmal die Fenster oder jede Woche: Sie entscheiden."),
        ("Immer dieselben Gesichter.", "Wir putzen selbst und schicken keine wechselnden Aushilfen."),
        ("Anfahrt kostenlos.", "Überall in Oberhausen."),
    ],
    "who": "Wir sind Amir und Yasin und haben Royal Clean in Oberhausen gegründet. Bei uns erreichen Sie immer einen von uns direkt.",
    "qr": "privat",
}
GEWERBE = {
    "title": "Flyer Gewerbe",
    "tag": "Gebäudereinigung<br>aus Oberhausen",
    "h1": "Foto schicken.<br>Angebot bekommen.",
    "sub": "Schicken Sie uns per WhatsApp ein paar Fotos Ihrer Räume. Sie bekommen innerhalb von 24&nbsp;Stunden ein festes Angebot. Kostenlos und unverbindlich.",
    "chat_photo": "img/foto-gastraum-dreckig.jpg",
    "chat_q": "Hallo! Wir suchen eine Reinigung für unser Büro, zweimal pro Woche nach Feierabend.",
    "chat_a": "Danke für die Fotos! Ihr Angebot kommt heute noch. Sollen wir für Donnerstag eine Besichtigung ausmachen?",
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
        ("Feste Ansprechpartner.", "Wir reinigen selbst und kennen Ihren Betrieb."),
    ],
    "who": "Wir sind Amir und Yasin und haben Royal Clean in Oberhausen gegründet. Bei uns erreichen Sie immer einen von uns direkt.",
    "qr": "gewerbe",
}

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h13M13 6l6 6-6 6"/></svg>'


def page(d):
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
  <header class="top">
    <img class="logo" src="../assets/img/logo-full-720.webp" alt="Royal Clean Services AY">
    <p>{d["tag"]}</p>
  </header>
  <h1>{d["h1"]}</h1>
  <p class="sub">{d["sub"]}</p>
  <div class="chat" aria-label="Beispiel einer Anfrage per WhatsApp">
    <div class="msg out">
      <img src="{d["chat_photo"]}" alt="">
      <p>{d["chat_q"]}</p>
      <time>18:42</time>
    </div>
    <div class="msg in">
      <strong>Royal Clean</strong>
      <p>{d["chat_a"]}</p>
      <time>18:51</time>
    </div>
  </div>
  <div class="cta">
    <div class="qr"><img src="qr-{d["qr"]}.svg" alt="QR-Code: WhatsApp an Royal Clean"></div>
    <div class="cta-text">
      <p class="do">Scannen, Foto schicken {ARROW}</p>
      <p class="or">oder anrufen</p>
      <p class="tel">0176 76275792</p>
    </div>
  </div>
</section>

<section class="page back">
  <div class="inner">
    <h2>{d["services_h"]}</h2>
    <ul class="services">{services}</ul>
    <h2 class="h-why">Warum Royal Clean</h2>
    <ul class="reasons">{reasons}</ul>
  </div>
  <div class="contact">
    <p class="who">{d["who"]}</p>
    <div class="row">
      <div class="qr"><img src="qr-{d["qr"]}.svg" alt="QR-Code: WhatsApp an Royal Clean"></div>
      <div>
        <p class="do">Foto per WhatsApp schicken<br>oder einfach anrufen:</p>
        <p class="tel">0176 76275792</p>
        <p class="ways">royalclean-ay.de</p>
      </div>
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
