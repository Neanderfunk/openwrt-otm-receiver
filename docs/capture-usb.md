# Mitschnitt auf USB-Stick

Das Zusatzpaket `otm-capture-usb` speichert die empfangenen Frames zusätzlich als pcap auf einen
USB-Stick, auch ohne Netz. Es ist **nicht** in den fertigen Images, man baut es selbst dazu
(ab otm-bridge 0.20.0, Gerät mit USB-Anschluss):

```
OWRT_VER=25.12.4 PROFILES="tplink_tl-wdr3600-v1" \
  OTM_AUTOUPDATER=0 OTM_EXTRA_PACKAGES="otm-capture-usb" ./build.sh
```

Ohne `OTM_AUTOUPDATER=0` ersetzt das nächste Update das Image durch das normale, und das Paket
ist weg. Weitere Bauoptionen: [bauen.md](bauen.md).

## Benutzen

1. Stick mit **FAT32** formatieren (exFAT, NTFS und ext4 gehen nicht) und einstecken. Mehr ist
   nicht nötig, der Stick darf auch später dazukommen.
2. Nach spätestens etwa 15 Minuten liegen die ersten Dateien unter
   `otm-capture/<Tag>/<Datum>-<Uhrzeit>-<Knoten>.pcap` (UTC), lesbar mit Wireshark.
3. Abziehen geht jederzeit. Sofort schreiben: `otm-capture flush`, Zustand: `otm-capture status`,
   Meldungen: `logread -e otm-capture`.

Die Dateien enthalten die vollständigen Funktelegramme samt Positionen der Fahrzeuge.
Entsprechend sorgsam damit umgehen.

## Wie geschrieben wird

- Die Bridge sammelt im RAM. Alle 15 Minuten, bei viel Verkehr früher, wird der Stick
  eingehängt, beschrieben und wieder ausgehängt.
- Geschrieben wird nur unter `otm-capture/`, nie ins Wurzelverzeichnis und nie in den internen
  Flash. Ohne Stick bleiben die letzten 4 MB im RAM, Älteres fällt weg.
- Ist der Stick voll, werden die ältesten Mitschnitte gelöscht. Andere Dateien bleiben.
- Wurde der Strom beim Schreiben getrennt, repariert `fsck.fat` den Stick vor dem nächsten
  Schreiben. Reicht dafür der RAM nicht (sehr große Sticks an kleinen Geräten), steht das im Log.
- Bei einem Stromausfall fehlt, was noch im RAM lag. Ein normaler Neustart schreibt den Rest
  vorher weg, ein Firmware-Update nicht (vorher `otm-capture flush`).
- War die Uhr beim Schreiben noch nicht gestellt, endet der Name auf `-notime`.

## Einstellungen

`/etc/config/otm-capture`, danach `service otm-bridge restart; service otm-capture restart`:

| Option | Vorgabe | Bedeutung |
|---|---|---|
| `enabled` | `1` | Mitschnitt an/aus |
| `interval` | `900` | Sekunden zwischen zwei Schreibvorgängen |
| `buffer_kb` | `4096` | Puffer im RAM |
| `reserve_mb` | `32` | so viel bleibt auf dem Stick frei |

## Test (23.12.2026)

In einer VM ([Skripte](../werkzeug/vm-test/LIESMICH.md), OpenWrt 25.12.7, simuliertes WLAN und simulierter USB-Stick), nicht auf echter
Hardware: ohne Stick, Stick mit ext4, voller Stick, Abziehen und Stromausfall mitten im
Schreiben, normaler Neustart. Danach war das Dateisystem jeweils in Ordnung und keine neue Datei
beschädigt.
