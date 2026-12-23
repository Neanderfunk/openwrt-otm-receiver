# Gerätekandidaten für den OTM-Empfänger

Stand der Marktübersicht 14.09.2026 (Geräteliste und Befunde ergänzt bis 01.11.2026). Voraussetzung ist ein **5-GHz-Funkteil mit ath9k-Treiber**. Nur dort
lassen sich die ITS-Kanäle und 10 MHz (Half-Rate) nachrüsten. Geräte, deren 5 GHz über
ath10k, mt76 o. Ä. läuft, scheiden aus (siehe unten).

- **Verbreitung**: Gluon-Knoten in den Freifunk-Karten, jeweils das Maximum aus dem
  Darmstädter Census (`gluon_model_total`, 33k Knoten) und der föderierten ffmuc-Karte
  (28k Knoten mit Modell). Beide überschneiden sich stark. Die Zahl sagt, wie viele Geräte
  im Umlauf sind und bei Freifunkern herumliegen.
- **Hardware**: OpenWrt Table of Hardware (Dump vom 14.09.2026), dazu Device-Tree und
  Image-Liste von OpenWrt 21.02.7, ergänzt um die AR9580-Liste von Matthias Walther aus dem
  OTM-Chat (19.05.2026).
- **Preise**: Angebote auf Kleinanzeigen am 14.09.2026 abends (Festpreise und VB), gebraucht.
  eBay und Geizhals ließen sich nicht automatisch abfragen (Bot-Schutz, HTTP 403).
- **21.02.7**: ✔ = fertiges Release-Image von OpenWrt 21.02.7. Das war im September die
  Bauvorlage. Seit Oktober 2026 bauen wir mit **25.12.4**; welche Geräte es dort als fertiges
  Image gibt, steht in der README (Abschnitt Geräte) und in `release.sh`. Seit dem 01.11.2026
  sind alle Geräte aus den Tabellen „Indoor“ und „Outdoor“ im Release, außer der AirGrid M5 XM.
  Für die dort nachgetragenen
  Geräte stammen die Hardwareangaben nur aus der Table of Hardware, die Knotenzahlen nur aus
  dem Darmstädter Census vom 01.11.2026.

Einschränkung für alle Geräte: Frontends und Antennen sind laut Datenblatt bis 5.85 GHz
spezifiziert. Wie viel bei 5.9 GHz verloren geht, muss man je Gerät messen
(`werkzeug/baseline-24h.sh`), und manche Geräte empfangen dort gar nichts (siehe
[Taub trotz passendem Chip](#taub-trotz-passendem-chip)).

## Indoor

| Gerät | 5 GHz | RAM/Flash (MB) | 21.02.7 | Freifunk-Knoten | Kleinanzeigen | Bemerkung |
|---|---|---|---|---|---|---|
| **TP-Link TL-WDR3600 v1** | AR9582, 2x2 | 128/8 | ✔ | 660 | 10–30 € (7, u. a. 5 Stück à 15 € VB) | **am Gerät getestet**, läuft out of the box |
| **TP-Link TL-WDR4300 v1** | AR9580, 3x3 | 128/8 | ✔ | 644 | 15–25 € (7) | Referenz (lief 90 Tage unter 25.12), Image gebaut |
| **AVM FRITZ!Box 3370** (Rev. 2) | AR9380, wahlweise 2.4/5 | 128/NAND | ✔ | 19 | meist 10 €, 4–25 € (25) | am billigsten und am leichtesten zu bekommen; nur Rev. 2 (Hynix/Micron); AVM-Kalibrierdaten prüfen |
| **AVM FRITZ!WLAN Repeater 300E** | AR9382, wahlweise 2.4/5 | 64/16 | ✔ | 21 | 15–30 € (12) | Steckdosengerät, gut fürs Fenster zur Straße; Kalibrierdaten prüfen |
| TP-Link TL-WDR4900 v1 | AR9580 | 128/16 | ✔ (mpc85xx) | 165 | ~30 € (1) | PowerPC, eigenes Target; im Release ab 20.10.2026 |
| TP-Link TL-WDR4900 v2 | AR9580 | ?/8 | ✔ (ath79) | | | QCA9558-Platine, 5 GHz ebenfalls AR9580 (PCI 168c:0033); im Release ab 20.10.2026 |
| TP-Link TL-WDR4310 v1, Mercury MW4530R v1 | AR9580 | 128/8 | ✔ | ~0 | nicht abgefragt | Schwester bzw. Klon des WDR4300 |
| Enterasys WS-AP3710i | AR9590, 3x3 | 256/32 | ✔ (mpc85xx) | 75 | 29 €/Stück (Posten mit 30+) | Enterprise-AP, PoE; WS-AP3705i ✔ (6 Knoten), WS-AP3715i in 21.02.7 nur snapshot |
| Aerohive HiveAP-330 | AR9390 (mPCIe) | 256/64 | ✔ (mpc85xx) | 49 | keins | HiveAP-121: AR9382, ✔ (ath79-nand), 12 Knoten, im Feld (Dezember 2026) |
| Netgear WNDR3700 v1/v2, WNDR3800 | AR9220 | 64–128/8–16 | ✔ | ~60 | WNDR3700 8–25 € (10) | ältere 802.11n-Generation; v4 und WNDR4300 mit AR9580 (NAND) |
| Netgear WNDR4300 v2, WNDR4500 v3 | AR9580 (SoC QCA9563 nur 2.4 GHz) | 128/NAND | ✔ | ~0 | nicht abgefragt | |
| TP-Link TL-WDR3500 v1 | AR9582 | 128/8 | ✔ | 34 | Einzelstück | |
| Ubiquiti UniFi AP Pro (UAP-PRO) | AR958x-Familie (PCI 168c:0033), SoC AR9344 | 128/16 | ✔ | 28 | 1 Posten: 7 Stück 45 € | nicht mit UAP-AC-Pro (ath10k) verwechseln; die ToH nennt fälschlich AR9280 |
| AVM FRITZ!Box 3390 | AR9580-Klasse | 128/NAND | ✘ (erst ab 22.03) | ~0 | 8–39 € (13) | Münsters Referenzgerät (25.12); für uns braucht es einen Backport |
| D-Link DIR-825 B1/B2 · C1 | AR9220 · AR9382 | 64/8 · 128/16 | ✔ | ~10 | 5–30 € (3) | Revision steht selten in der Anzeige |
| Aruba AP-105 | AR9220 | 128/16 | ✔ | 7 | 4 Stück 20 € VB | im Feld seit 28.10.2026 mit einem Eigenbau |
| Buffalo WZR-HP-AG300H / WZR-600DHP | AR9220 | 128/32 | ✔ | 6 | nicht abgefragt | im Release ab 21.10.2026 |
| Meraki MR16, Open-Mesh MR900 v1/v2 | AR9220 · AR9580 | 64/16 · 128/16 | ✔ | 4 · 5 | nicht abgefragt | selten |
| Linksys EA4500 v3, EnGenius ESR900 | AR9580 | 128 | ✘ (erst ab 22.03 bzw. 15.05/später) | ~0 | nicht abgefragt | |
| Extreme Networks WS-AP3825i | AR9590 und QCA9890 | 256/64 | | 39 | nicht abgefragt | im Feld (Dezember 2026); nur der AR9590 läuft mit ath9k, der QCA9890 mit ath10k |
| TP-Link TL-WR2543ND v1 | AR9380 | 64/8 | | 13 | nicht abgefragt | |
| HPE MSM460 | 2x AR9390 (mPCIe) | 256/NAND | | 8 | nicht abgefragt | |
| Fortinet FAP-220-B · FAP-221-B | AR9220 · AR9382 | 64/16 | | | nicht abgefragt | selten |
| Huawei AP6010DN | AR9580 | 128/32 | | | nicht abgefragt | selten |
| Ruckus ZF7351, ZF7363 · ZF7372 | AR9220 · AR9582 | 64/16 · 128/32 | | | nicht abgefragt | selten |

## Outdoor

| Gerät | 5 GHz | RAM/Flash (MB) | 21.02.7 | Freifunk-Knoten | Kleinanzeigen | Bemerkung |
|---|---|---|---|---|---|---|
| **Ubiquiti NanoStation M5 / Loco M5 (XW)** | AR9342 | 64/8 | ✔ | ~230* | 35–70 €/Stück (7) | Sektorantenne, auf die Straße richten |
| Ubiquiti NanoStation M5 / Loco M5 (XM) | AR9280 | 32/8 | ✔ | 7+* | (s. o.) | 32 MB reichen ohne Gluon (WDR3600 belegt 17 MB) |
| **TP-Link CPE510 v1–v3**, CPE610 v1/v2, WBS510 v1/v2 | AR9344 | 64/8 | ✔ | ~65 | 30–40 €/Stück (3) | wird noch neu verkauft; auch Münster nennt ihn |
| Ubiquiti Bullet M5 (XM/XW) | AR9280 / AR9342 | 32/8 / 64/8 | ✔ | 17* | 1 Angebot | Antenne frei wählbar (N-Buchse); XW: `ubnt_bullet-m-xw`, XM: `ubnt_bullet-m-ar7240`/`-ar7241` (21.02.7) |
| Ubiquiti Rocket M5 (XM/XW) | AR9280 / AR9342 | 64/8 | ✔ | ~5 | keins | Antenne frei wählbar; XW: Image `ubnt_bullet-m-xw`, XM: `ubnt_rocket-m` (25.12.4, 64 MB) |
| Ubiquiti LiteBeam M5 (XW) | AR9342 | 64/8 | ✘ (25.12.4: ✔, im Betrieb) | 0 | 50–70 € (2) | Richtantenne 23 dBi; Flash-Schreibschutz, siehe [litebeam-flash-schutz.md](litebeam-flash-schutz.md) |
| Ubiquiti NanoBeam M5 (XW) | AR9342 | 64/8 | ✘ (25.12.4: ✔, ungetestet) | 2 | keins | Image `ubnt_nanostation-loco-m-xw` (OpenWrt: dasselbe Gerät für NanoBeam M5, PowerBeam M5 300, AirGrid M5 HP) |
| Ubiquiti PowerBeam M5 (XW) | AR9342 | 64/8 | ✘ (25.12.4: ✔, ungetestet) | 2 | keins | Image `ubnt_powerbeam-m5-xw` |
| Ubiquiti AirGrid M5 (XM) | AR9280 | 32/8 | ✘ | – | nicht abgefragt | |
| MikroTik SXT Lite5, LHG 5 | AR9344 | 64/16–NAND | ✘ (erst ab 22.03/23.05) | – | nicht abgefragt | werden noch neu verkauft; SXT Lite5 im Feld (seit November 2026) |
| Aruba AP-175 | 2x AR9220 | 128/16 | | | nicht abgefragt | Outdoor-Schwester des AP-105 |

\* Die Gluon-Modellnamen der Ubiquiti-M-Serie („Nanostation M (XW)“, „Loco M (XW)“,
„Bullet M“) unterscheiden **nicht zwischen M2 und M5**. M2 (2.4 GHz) ist ungeeignet und
bei Freifunk häufiger. Die Zahlen sind deshalb Obergrenzen.

Warum viele Ubiquiti-M-Geräte (Rocket, NanoStation u. a.) bei Gluon herausgefallen sind
(adorfer, 17.10.2026): Ihre Sendeleistung war zu hoch und ließ sich nicht sinnvoll
kalibrieren (externe Antennen als Vorgabe), und die Gluon-Maintainer wollten das Risiko nicht
mehr tragen, dafür belangt zu werden. Für OTM gilt das nicht: Die Images senden auf diesen
Geräten gar nicht (Radios in `/etc/config/wireless` aus, ITS-Band in der regdb mit `NO-IR`,
nur ein Monitor-Interface). Gesendet wird nur beim WLAN-Rückfall auf 2.4 GHz, und den gibt es
nur auf Geräten mit eigenem 2.4-GHz-Funkteil; die Ubiquiti-M-Geräte haben keins. Welches OTM-Image zu welchem Ubiquiti-Gerät gehört
(XM oder XW, und wie man das erkennt): Tabelle „Ubiquiti: welches Image?“ in der README.

## Antennen als Kaufkriterium

Bei **abnehmbaren Antennen** ist unklar, womit das Gerät tatsächlich läuft. Gebraucht
bekommt man oft beliebige Antennen dazu, auch reine 2.4-GHz-Dipole. Ohne einen VNA über
6 GHz lässt sich das nicht nachprüfen, und im Betrieb fällt es nie auf. **Eingebaute
Antennen** sind zwar auch nur bis 5.85 GHz spezifiziert, aber bei jedem Exemplar gleich.
Messergebnisse gelten dann für alle Geräte dieses Typs.

Empfehlung: Geräte mit eingebauten Antennen vorziehen. Wer ein Gerät mit abnehmbaren
Antennen nutzt, sollte die Antennen per Referenzmessung prüfen (siehe
`docs/testmatrix.md`, Abschnitt Antennen).

| Antennen | Geräte |
|---|---|
| **eingebaut** | FRITZ!Box 3370 und 3390, FRITZ!WLAN Repeater 300E, Enterasys WS-AP3710i/3705i, Aerohive HiveAP-121/330, Netgear WNDR3700/3800/4300, UniFi AP Pro, Aruba AP-105, Meraki MR16 |
| **eingebaut, für 5 GHz ausgelegt (outdoor)** | NanoStation (Loco) M5, LiteBeam/NanoBeam/PowerBeam M5, TP-Link CPE510/CPE610, MikroTik SXT/LHG |
| **abnehmbar** | TL-WDR3600 (2×), TL-WDR4300 (3×), TL-WDR4900 v1 (3×), D-Link DIR-825 (prüfen), Bullet M5 und Rocket M5 (N-Buchse; Außenantennen tragen meist ein Band-Etikett) |
| prüfen | Buffalo WZR-HP-AG300H |

## Sonderfälle (unerprobt)

- **x86 mit mPCIe-Karte** (PC Engines APU, alte Thin Clients) mit AR9280/AR938x/AR958x-Karte.
  Das war die Referenzplattform von OpenWrt-V2X. Dafür braucht es ein x86-Profil in `build.sh`.
- **USB-Sticks mit ath9k_htc und 5 GHz** (AR7010 + AR9280, z. B. Netgear WNDA3200). Die
  Patches betreffen den Code, den ath9k und ath9k_htc gemeinsam nutzen. Ob Half-Rate über
  die HTC-Firmware funktioniert, ist nicht geprüft.

## Taub trotz passendem Chip

Nicht jedes Gerät mit ath9k-Chip empfängt 5.9 GHz, und der Grund lässt sich nicht immer
klären. Beispiel aus dem Oktober 2026: ein Nachbau der NanoStation M5 XM (YF5300-G22P16,
AR7241 + AR9280, Weboberfläche und `board.info` von Ubiquiti abgeschrieben).

- Treiber, Regdomain und 10-MHz-Betrieb wie bei den anderen Geräten: `mon0` lief auf
  5900 MHz, der Rauschwert war unauffällig (-95 dBm), die Bridge verbunden. Es kamen nur
  keine Frames an.
- Sendetest: Eine CPE510 sendete OCB-Testframes mit 10 MHz. Auf 5745 MHz: 20 gesendet, 21
  empfangen. Auf 5825 und 5865 MHz: je 21 gesendet, 0 empfangen. Normaler 20-MHz-Verkehr kam
  ebenfalls nur bis 5745 MHz an.
- Ausgeschlossen: die GPIOs des AR9280 (alle 10 einzeln high und low, keine Änderung) und die
  Kalibrierdaten in der ART-Partition (5-GHz-Stützstellen 5300-5825 MHz glatt, Zielleistung
  und CTL-Kanten bis 5825 MHz unauffällig; der Empfang hängt an diesen Tabellen ohnehin nicht).
- Originale NanoStation M5 XM empfangen laut AREDN bis 5925 MHz.
- Vermutung, nicht belegt: Bandfilter oder Frontend des Nachbaus enden unter 5.8 GHz.

Folgen:

- Wer einen neuen Gerätetyp oder Nachbau draußen aufhängen will, prüft ihn besser vorher am
  Fenster mit echtem Verkehr oder mit einem Sendetest. Für die Aufnahme in den Release ist das
  keine Bedingung: Der Beweis sind Frames im Feld.
- Ein Empfänger, der lange nichts meldet, kann taub sein und nicht nur ungünstig stehen. Das
  soll die Empfangs-Health-Metrik erkennen (siehe README, Abschnitt MQTT).

## mt76 (MediaTek): 10 MHz nur auf dem Papier

Versuch am 16.10.2026 mit einer Cudy WR3000 v1 (MT7981, Treiber mt7915): Der Treiber lässt
sich auf 10 MHz bringen, die Firmware empfängt aber weiter mit 20 MHz, im Normal- wie im
Testmodus. Für ITS-G5 damit unbrauchbar. Alle Einzelheiten samt Chip-Revision,
Firmware-Ständen und Prüfsummen, auf die sich das Ergebnis bezieht:
[mt76-its-versuch.md](mt76-its-versuch.md).

## Ungeeignet (häufig gefragt)

| Gerät | Grund |
|---|---|
| UniFi AC Mesh / Lite / LR / Pro, LiteBeam 5AC (Gen1/Gen2), NanoStation 5AC, PowerBeam 5AC | 5 GHz über ath10k (QCA988x): keine 10-MHz-Kanäle, PHY in der Firmware |
| TP-Link Archer C7 (alle), FRITZ!Box 4040, sämtliche IPQ40xx-Geräte | 5 GHz über ath10k |
| Archer C50/C6 v3, alle MediaTek-Geräte | mt76: keine 10-MHz-Kanäle (Firmware empfängt mit 20 MHz, siehe oben) |
| NanoStation M2 / Loco M2, Bullet M2, Rocket M2, UniFi AP, AP Outdoor+ | nur 2.4 GHz |
| FRITZ!Box 7362 SL, 7412 | nur 2.4 GHz |
