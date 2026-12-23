# Stand und Planung

Stand 23.12.2026. Was schon im Code steckt, aber noch in keinem Release, und was davor zu tun ist.
Aktuelles Release: 202610221435 (otm-bridge 0.18.11, OpenWrt 25.12.4, Ubiquiti XM: 21.02.7).

## Im Code, noch nicht im Release

| Ab Version | Was | Bisher geprüft | Es fehlt |
|---|---|---|---|
| 0.18.12 | FRITZ!Box 3370 Rev. 2: WLAN-Taster führt in den Config-Mode ([einstellungen.md](einstellungen.md)) | Image gebaut | Test am Gerät |
| 0.19.0 | eigenes WLAN mit Passwort als Uplink, Dualband-Geräte ([wlan-rueckfall.md](wlan-rueckfall.md), [Issue 2](https://github.com/Neanderfunk/openwrt-otm-receiver/issues/2)) | VM, Image gebaut | Test am WDR3600 oder WDR4300 |
| 0.20.0 | Mitschnitt auf USB-Stick, Zusatzpaket nur für Selbstbauer ([capture-usb.md](capture-usb.md), [Issue 1](https://github.com/Neanderfunk/openwrt-otm-receiver/issues/1)) | VM, Image gebaut | Test am WDR3600 oder WDR4300 mit echtem Stick |

Wer das vorher ausprobieren möchte, baut selbst, siehe [bauen.md](bauen.md). Die VM-Tests liegen
unter [werkzeug/vm-test](../werkzeug/vm-test/LIESMICH.md).

## Nächstes Release

Vorschlag, noch nicht entschieden: OpenWrt 25.12.7 statt 25.12.4, dazu die Punkte oben.

- Probebauten mit 25.12.7 gelungen: WDR3600, CPE510 v1, NanoStation Loco M5 XW, FRITZ!Box 3370
  Rev. 2 (Micron). Die Patches passen unverändert.
- Noch nicht mit 25.12.7 gebaut: die Targets `ath79/nand`, `ath79/mikrotik` und `mpc85xx`.
- Noch auf keinem Gerät gelaufen.

## Test am Gerät

Gebraucht wird ein WDR3600 oder WDR4300, am besten mit serieller Konsole, dazu ein USB-Stick (FAT32).

1. **Grundfunktion mit 25.12.7:** Update mit erhaltenen Einstellungen, Config-Mode per Taster,
   Tunnel, Empfang wie vorher.
2. **Eigenes WLAN:** eintragen, LAN abziehen, Uplink kommt über das WLAN; LAN zurück, WLAN geht
   aus; falsches Passwort, dann Freifunk. Empfang auf 5.9 GHz läuft dabei weiter.
3. **USB-Stick:** einstecken, nach 15 Minuten Dateien da und in Wireshark lesbar; Strom mehrmals
   hart trennen, auch mit eingestecktem Stick kurz vor und während des Schreibens; danach den
   Stick am PC prüfen.
4. **RAM:** freier Speicher mit vollem Puffer, und ob `fsck.fat` bei einem großen Stick läuft.

## Offen bei einzelnen Geräten

- **NanoStation M5 XW:** Netzwerk-Korrektur aus 0.18.9 am Gerät noch nicht bestätigt.
- **Gebaut, aber noch nicht im Feld gesehen:** siehe Tabelle in der [README](../README.md#geräte).
  Rückmeldungen dazu sind willkommen.
