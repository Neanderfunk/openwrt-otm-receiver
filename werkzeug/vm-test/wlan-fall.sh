# siehe LIESMICH.md
# fall.sh <titel> <ssid> <key> <sekunden>
uci set otm-bridge.uplink.ssid="$2"; uci set otm-bridge.uplink.key="$3"; uci set otm-bridge.uplink.lan_timeout=2; uci set otm-bridge.uplink.wlan_timeout=15; uci commit otm-bridge
echo "##### $1"; logread -f -e otm-uplink > /tmp/lg & L=$!
/usr/libexec/otm-uplink & U=$!
i=0; while [ $i -lt $4 ]; do grep -q "uplink via" /tmp/lg && break; sleep 1; i=$((i+1)); done; sleep 1
ip -4 -o a s dev wlan24 2>/dev/null | awk '{print "Adresse", $4}'; ls -l /var/run/otm-uplink-wpa.conf 2>/dev/null
[ -n "$5" ] && eval "$5"
kill $U; sleep 2; kill $L; sed 's/.*otm-uplink: /  /' /tmp/lg
echo "danach: wpa=$(pgrep -f otm-uplink-wpa | wc -l) wlan24=$(ls /sys/class/net | grep -c wlan24) conf=$(ls /var/run/otm-uplink* 2>/dev/null | wc -l)"
