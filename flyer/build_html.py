"""Erzeugt privat.html und gewerbe.html. Texte hier ändern, dann: python3 build_html.py && node build.js"""
from pathlib import Path

ICON = {
    "price": '<svg viewBox="0 0 24 24" fill="none" stroke="#8A6A1F" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12V4h8l10 10-8 8L3 12Z"/><circle cx="7.5" cy="8.5" r="1.5"/></svg>',
    "pay":   '<svg viewBox="0 0 24 24" fill="none" stroke="#8A6A1F" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>',
    "free":  '<svg viewBox="0 0 24 24" fill="none" stroke="#8A6A1F" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 7.5-2"/></svg>',
    "moon":  '<svg viewBox="0 0 24 24" fill="none" stroke="#8A6A1F" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5Z"/></svg>',
}
SCRIBBLE = '<svg viewBox="0 0 200 20" preserveAspectRatio="none"><path d="M4 12 C 50 4, 120 6, 196 9 M 20 16 C 80 10, 140 12, 180 14" fill="none" stroke="#D6A83E" stroke-width="3" stroke-linecap="round"/></svg>'

def head(title):
    return f'<!doctype html>\n<html lang="de">\n<head>\n<meta charset="utf-8">\n<title>{title} – Royal Clean Services AY</title>\n<link rel="stylesheet" href="flyer.css">\n</head>\n<body>\n'

def front(body, bar_t, bar_items):
    items = ''.join(f'<i>{x}</i>' for x in bar_items)
    return f'''<section class="page front">
  <img class="logo" src="../assets/img/logo-full-720.webp" alt="Royal Clean Services AY">
  <p class="who">Reinigungsfirma aus Oberhausen</p>
  {body}
  <div class="checks"><span>Inhaber putzen selbst</span><span>Festpreis vorher</span><span>Kein Vertrag</span></div>
  <div class="offer-bar">
    <p class="t">{bar_t}</p>
    <p class="s">{items}</p>
    <div class="turn">Ihr 30-%-Gutschein <b>Rückseite</b> ↻</div>
  </div>
</section>
'''

def back(letter, trust, chips_label, chips, code, qr):
    t = ''.join(f'<div>{ICON[i]}<b>{b}</b><span>{s}</span></div>' for i, b, s in trust)
    c = ''.join(f'<span>{x}</span>' for x in chips)
    return f'''<section class="page back">
  <div class="top">
    <div class="hello">
      <div class="faces"><div class="face">A</div><div class="face">Y</div></div>
      <h2><small>Wer kommt zu Ihnen?</small>Hallo, wir sind<br>Amir &amp; Yasin.</h2>
    </div>
    <p class="letter">{letter}</p>
    <p class="sig">Amir &amp; Yasin</p>
    <div class="trust">{t}</div>
    <p class="chips-label">{chips_label}</p>
    <div class="chips">{c}</div>
  </div>
  <div class="voucher"><span class="scissors">✂</span><div class="in">
    <div>
      <p class="v-tag">Gutschein</p>
      <p class="v-big gold-text">30 %</p>
      <p class="v-what">auf Ihre erste Reinigung</p>
      <ol class="steps">
        <li><span><b>Scannen</b> – WhatsApp öffnet sich</span></li>
        <li><span><b>Foto schicken</b>, was sauber werden soll</span></li>
        <li><span><b>Festpreis</b> innerhalb von 24 Std.</span></li>
      </ol>
    </div>
    <div><div class="qr"><img src="qr-{qr}.svg" alt="QR-Code WhatsApp"></div><p class="qr-cap">Hier scannen</p></div>
    <div class="v-code"><span>Code {code}</span><span>Gültig bis 31.03.2027</span></div>
  </div></div>
  <div class="phone"><span>WhatsApp oder Anruf</span><strong>0176 76275792</strong></div>
  <p class="fine">Für Neukunden, einmal pro Haushalt bzw. Betrieb, Code {code} bei der Anfrage nennen. Nicht mit anderen Rabatten kombinierbar.<br>Royal Clean Services AY GbR · Mülheimer Straße 128 · 46045 Oberhausen · royalclean-ay.de</p>
</section>
'''

privat = head("Flyer Privatkunden") + front(f'''
  <div class="big-num gold-text">52</div>
  <p class="l1">Samstage hat Ihr Jahr.</p>
  <p class="l2">Wie viele davon verbringen Sie<br>mit <b>Putzen, Fenstern und Staubsaugen?</b></p>
  <p class="punch">Ab jetzt: keinen mehr.{SCRIBBLE}</p>''',
    "Wir reinigen für Sie",
    ["Wohnung &amp; Haus", "Fenster", "Polster", "Treppenhaus", "Umzug"],
) + back(
    'Wir haben Royal Clean in Oberhausen gegründet und putzen <b>selbst</b>, bei jedem Auftrag. '
    'In Ihre Wohnung kommen also keine Fremden, sondern immer wir zwei. Sie erreichen uns direkt, ohne Hotline. '
    'Wir sind neu – darum zählt für uns jeder einzelne Kunde.',
    [("price", "Festpreis vorher", "Sie wissen vorher, was es kostet."),
     ("pay", "Erst sauber, dann zahlen", "Bezahlt wird nach der Arbeit."),
     ("free", "Kein Vertrag", "Einmalig oder regelmäßig.")],
    "Auch einmalig, zum Beispiel",
    ["Fenster putzen", "Frühjahrsputz", "Sofa &amp; Teppich", "Umzugsreinigung", "Treppenhaus", "Terrasse"],
    "PRIVAT30", "privat",
) + "</body>\n</html>\n"

gewerbe = head("Flyer Gewerbe") + front(f'''
  <div class="lines">
    <p><small>Restaurant &amp; Café</small>Ihre Gäste sehen die <b>Toilette.</b></p>
    <p><small>Hotel &amp; Pension</small>Ihre Gäste sehen das <b>Bad.</b></p>
    <p><small>Laden, Büro &amp; Praxis</small>Ihre Kunden sehen die <b>Fenster.</b></p>
  </div>
  <p class="verdict">Und alle urteilen <em>sofort.</em>{SCRIBBLE}</p>''',
    "Gebäudereinigung für Betriebe",
    ["Unterhaltsreinigung", "Fenster &amp; Glas", "Hotel &amp; Gastro", "Grundreinigung"],
) + back(
    'Wir haben Royal Clean in Oberhausen gegründet und reinigen <b>selbst</b>. '
    'Sie haben feste Ansprechpartner, die Ihren Betrieb kennen, und erreichen uns direkt, ohne Hotline. '
    'Wir sind neu – darum zählt für uns jeder Auftrag, auch der kleine.',
    [("price", "Festpreis vorher", "Keine versteckten Kosten."),
     ("moon", "Zu Ihren Zeiten", "Vor Öffnung oder nach Feierabend."),
     ("free", "Kein Vertrag", "Auch einmalig, auch nur Fenster.")],
    "Wir reinigen für",
    ["Restaurants &amp; Cafés", "Hotels &amp; Pensionen", "Büros &amp; Praxen", "Läden &amp; Schaufenster", "Hausverwaltungen"],
    "GEWERBE30", "gewerbe",
) + "</body>\n</html>\n"

here = Path(__file__).parent
(here / "privat.html").write_text(privat)
(here / "gewerbe.html").write_text(gewerbe)
