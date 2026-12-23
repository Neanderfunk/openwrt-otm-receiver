# siehe LIESMICH.md
service wpad stop; service dnsmasq stop
rmmod mac80211_hwsim; insmod mac80211_hwsim radios=4; sleep 2
ls /sys/class/ieee80211 | tr '\n' ' '; . /lib/otm-bridge/functions.sh
echo "ITS=$(otm_its_phy 5900) 24=$(otm_24_phy 5900)"
set -- $(ls /sys/class/ieee80211 | tail -n 2)
for x in 1 2; do eval p=\$$x; iw phy $p interface add ap$x type __ap; ip addr add 10.$x.0.1/24 dev ap$x; done
A="driver=nl80211\nhw_mode=g\n"
printf "interface=ap1\n${A}channel=1\nssid=Mein WLAN \"ä\"\nwpa=2\nwpa_key_mgmt=WPA-PSK\nrsn_pairwise=CCMP\nwpa_passphrase=geh\"eim \$1 #x\n" > /tmp/ap1.conf
printf "interface=ap2\n${A}channel=6\nssid=Freifunk Test\n" > /tmp/ap2.conf
hostapd -B /tmp/ap1.conf >/tmp/h1; hostapd -B /tmp/ap2.conf >/tmp/h2; tail -n1 /tmp/h1 /tmp/h2
for x in 1 2; do dnsmasq -p 0 -i ap$x --bind-interfaces -F 10.$x.0.10,10.$x.0.99,1h -l /tmp/l$x -x /tmp/d$x.pid -C /dev/null --dhcp-option=3; done
uci set network.wan=interface; uci set network.wan.device=br-t; uci set network.wan.proto=dhcp
uci set network.brt=device; uci set network.brt.name=br-t; uci set network.brt.type=bridge; uci set network.brt.bridge_empty=1
uci set network.wwan=interface; uci set network.wwan.device=wlan24; uci set network.wwan.proto=dhcp; uci set network.wwan.auto=0; uci set network.wwan.metric=50; uci commit network
service network reload; sleep 3
