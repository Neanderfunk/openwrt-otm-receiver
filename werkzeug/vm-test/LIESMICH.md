# VM-Tests ohne Router

Testen WLAN-Uplink und USB-Mitschnitt in einer OpenWrt-VM (x86/64, QEMU/KVM). Funk kommt aus
`mac80211_hwsim`, der USB-Stick ist eine Image-Datei. Echte Hardware ersetzt das nicht: Treiber,
Flash-Größe, wenig RAM und echte Sticks bleiben ungeprüft.

Versuchsskripte, kein automatischer Test: Sie geben Zustände aus, bewertet wird von Hand.

## Vorbereiten

In einem eigenen Arbeitsverzeichnis (nicht im Repo), dort laufen auch alle Skripte:

1. `o.img`: OpenWrt-Image `x86-64-generic-ext4-combined`, entpackt und auf 512 MB vergrößert.
2. `k`, `k.pub`: Wegwerf-Schlüssel, `ssh-keygen -t ed25519 -N "" -f k`.
3. `python3 <repo>/werkzeug/vm-test/vm-einrichten.py` trägt Schlüssel und DHCP über die serielle
   Konsole ein. Danach SSH auf 127.0.0.1:2299.
4. `apk/`: mit dem x86-SDK gebaute Pakete `otm-bridge` und `otm-capture-usb`, dazu
   `libmosquitto-ssl` aus demselben SDK.
5. Leere Dateien für die Sticks: `vfat.img` (256 MB), `klein.img` und `ext.img` (je 64 MB).
   Formatiert werden sie in der VM.

Mit `kill $(cat q.pid)` die VM beenden, bevor `vm-einrichten.py` oder ein Skript mit `start()`
(1, 5) sie neu startet.

## USB-Mitschnitt

| Skript | Prüft |
|---|---|
| `usb-1-ohne-stick.py` | Pakete installieren, sammeln im RAM, Obergrenze |
| `usb-2-sticks.py` | ext4-Stick (wird abgelehnt), FAT-Stick, kleiner Stick |
| `usb-3-abziehen.py` | Stick mitten im Schreiben abziehen, wieder anstecken |
| `usb-4-stromausfall.py` | VM mitten im Schreiben hart beenden, danach Dateisystem prüfen |
| `usb-5-neustart.py` | normaler Neustart: Rest aus dem RAM ist auf dem Stick |

Damit der Moment „mitten im Schreiben“ trifft, bremst `langsam()` den Stick auf 30 kB/s.

## Eigenes WLAN

`wlan-aufbau.sh` in der VM ausführen (zwei Test-APs, eigenes WPA2-Netz und „Freifunk Test“),
dann `wlan-fall.sh <Titel> <SSID> <Passwort> <Sekunden>` je Fall; `wlan-ap-ausfall.sh` schaltet
den eigenen AP mitten im Betrieb ab. Die Skripte erwarten sich gegenseitig in `/tmp` der VM.
Dafür braucht es `hostapd`, `wpa-supplicant` und `kmod-mac80211-hwsim`.
