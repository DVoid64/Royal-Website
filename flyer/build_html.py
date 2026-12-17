"""Erzeugt privat.html und gewerbe.html. Texte hier ändern, dann:
python3 flyer/build_html.py && node flyer/build.js
"""
from pathlib import Path

TICK = '<svg viewBox="0 0 24 24" fill="none" stroke="#2457E0" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 13.5 9.5 19 20 5.5"/></svg>'
PHOTO = "img/germany-gasometer-oberhausen-neue-mitte.jpg"
PHOTO_CREDIT = 'Foto Gasometer: „Germany gasometer oberhausen neue mitte“ von Arne Müseler, CC BY-SA 4.0, via Wikimedia Commons.'


def head(title):
    return (f'<!doctype html>\n<html lang="de">\n<head>\n<meta charset="utf-8">\n'
            f'<title>{title} – Royal Clean Services AY</title>\n<link rel="stylesheet" href="flyer.css">\n</head>\n<body>\n')


def front(mast, h1, form_title, form_meta, cols, rows, after):
    th = ''.join(f'<th>{c}</th>' for c in cols)
    tr = ''.join(f'<tr><td>{a}</td><td class="who">{b}</td><td class="tick">{TICK}</td></tr>' for a, b in rows)
    return f'''<section class="page front">
  <header class="masthead">
    <img src="../assets/img/logo-full-720.webp" alt="Royal Clean Services AY">
    <p><b>Royal Clean Services AY</b>{mast}</p>
  </header>
  <h1>{h1}</h1>
  <div class="form">
    <div class="form-title"><strong>{form_title}</strong><span>{form_meta}</span></div>
    <table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>
  </div>
  <p class="after">{after}</p>
  <div class="offer">
    <span class="pct">30 %</span>
    <p><b>auf Ihre erste Reinigung.</b>Den Gutschein finden Sie auf der Rückseite.</p>
  </div>
</section>
'''


def back(h2, letter, promises, code, qr):
    li = ''.join(f'<li><b>{b}</b> {t}</li>' for b, t in promises)
    return f'''<section class="page back">
  <figure class="photo" style="background-image:url('{PHOTO}')"><figcaption>Oberhausen, Neue Mitte. Hier sind wir zu Hause.</figcaption></figure>
  <div class="body">
    <h2>{h2}</h2>
    <p class="letter">{letter}</p>
    <ul class="promises">{li}</ul>
  </div>
  <div class="coupon">
    <span class="cut">✂</span>
    <div class="field">
      <div>
        <div class="pct">30 %</div>
        <p class="what">auf Ihre erste Reinigung</p>
        <p class="how">QR-Code scannen und ein Foto schicken. Ihren Festpreis bekommen Sie innerhalb von 24 Stunden.</p>
        <p class="code">Code {code} · gültig bis 31.03.2027</p>
      </div>
      <div class="qr"><img src="qr-{qr}.svg" alt="QR-Code: WhatsApp an Royal Clean"></div>
    </div>
  </div>
  <div class="contact"><span>WhatsApp oder Anruf</span><strong>0176 76275792</strong></div>
  <p class="fine">Gutschein für Neukunden, einmal pro Haushalt bzw. Betrieb, Code bei der Anfrage nennen, nicht mit anderen Rabatten kombinierbar. Royal Clean Services AY GbR, Mülheimer Straße 128, 46045 Oberhausen, royalclean-ay.de. {PHOTO_CREDIT}</p>
</section>
'''


def struck(old):
    return f'<s>{old}</s><span class="pen">Royal Clean</span>'


privat = head("Flyer Privatkunden") + front(
    "Reinigung für Wohnung, Haus und Treppenhaus in Oberhausen.",
    "Ihr Putzplan,<br>neu verteilt.",
    "Putzplan", "Haushalt",
    ["Was", "Wer", "Erledigt"],
    [("Fenster", struck("ich")),
     ("Bad und Küche", struck("ich")),
     ("Böden", struck("ich")),
     ("Treppenhaus", struck("Nachbar")),
     ("Sofa, Teppich", struck("keiner"))],
    "Sie bekommen Ihre Zeit zurück. Wir putzen, einmalig oder jede Woche, zum Festpreis und ohne Vertrag.",
) + back(
    "Hallo, wir sind Amir und Yasin.",
    "Wir haben Royal Clean in Oberhausen gegründet und putzen selbst, bei jedem Auftrag. "
    "In Ihre Wohnung kommen also keine wechselnden Fremden, sondern wir. Sie erreichen uns direkt auf dem Handy, ohne Hotline. "
    "Wir sind neu, darum zählt für uns jeder Kunde.",
    [("Festpreis, bevor wir anfangen.", "Sie wissen vorher, was es kostet."),
     ("Bezahlt wird nach der Arbeit.", "Erst sauber, dann die Rechnung."),
     ("Kein Vertrag.", "Nur die Fenster, nur einmal: auch das machen wir.")],
    "PRIVAT30", "privat",
) + "</body>\n</html>\n"

gewerbe = head("Flyer Gewerbe") + front(
    "Reinigung für Restaurants, Hotels, Büros, Praxen und Läden in Oberhausen.",
    "Erledigt, bevor<br>Sie aufschließen.",
    "Reinigungsnachweis", "Morgens vor Öffnung",
    ["Uhrzeit", "Bereich, erledigt von", "Geprüft"],
    [("05:30", 'Küche und Theke <span class="pen">RC</span>'),
     ("06:00", 'Gastraum, Lobby, Böden <span class="pen">RC</span>'),
     ("06:30", 'Toiletten und Bäder <span class="pen">RC</span>'),
     ("07:00", 'Fenster und Schaufenster <span class="pen">RC</span>'),
     ("07:30", 'Eingang und Terrasse <span class="pen">RC</span>')],
    "Wenn Ihre ersten Gäste oder Kunden kommen, sind wir schon weg. Auch abends nach Feierabend, auch nur einmal, auch nur die Fenster.",
) + back(
    "Hallo, wir sind Amir und Yasin.",
    "Wir haben Royal Clean in Oberhausen gegründet und reinigen selbst. "
    "Sie haben feste Ansprechpartner, die Ihren Betrieb kennen, und erreichen uns direkt auf dem Handy, ohne Hotline. "
    "Wir sind neu, darum zählt für uns jeder Auftrag, auch der kleine.",
    [("Festpreis, bevor wir anfangen.", "Keine Stundenzettel, keine Überraschungen."),
     ("Zu Ihren Zeiten.", "Vor der Öffnung, nach Feierabend oder am Ruhetag."),
     ("Kein Vertrag, keine Mindestgröße.", "Vom Schaufenster bis zur ganzen Etage.")],
    "GEWERBE30", "gewerbe",
) + "</body>\n</html>\n"

here = Path(__file__).parent
(here / "privat.html").write_text(privat)
(here / "gewerbe.html").write_text(gewerbe)
