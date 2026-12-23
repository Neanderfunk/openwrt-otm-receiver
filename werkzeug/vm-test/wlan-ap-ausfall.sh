# siehe LIESMICH.md
killall otm-uplink logread 2>/dev/null; sleep 3
pgrep -f 'hostapd -B /tmp/ap[1]' >/dev/null || hostapd -B -P /tmp/h1.pid /tmp/ap1.conf | tail -1
[ -s /tmp/h1.pid ] || pgrep -f 'hostapd -B /tmp/ap[1]' > /tmp/h1.pid
sleep 1
sh /tmp/wlan-fall.sh "G wpad laeuft; AP faellt aus" 'Mein WLAN "ä"' 'geh"eim $1 x' 40 'kill $(cat /tmp/h1.pid); sleep 45; ip -4 -o a s dev wlan24'
echo "== Speicher"; free | head -2; otm-help | grep -A12 "WLAN-Rueckfall"
