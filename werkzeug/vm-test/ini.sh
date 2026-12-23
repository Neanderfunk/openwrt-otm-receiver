#!/bin/sh
rmmod mac80211_hwsim 2>/dev/null; insmod mac80211_hwsim radios=2; sleep 1
P=$(ls /sys/class/ieee80211 | tail -n1); iw phy $P interface add ap1 type __ap
printf "interface=ap1\ndriver=nl80211\nhw_mode=g\nchannel=1\nssid=Test\nbeacon_int=15\n" > /tmp/ap.conf; hostapd -B /tmp/ap.conf | tail -1
uci set otm-bridge.main.freq=2412; uci set otm-bridge.main.bw=HT20; uci set otm-bridge.main.broker=mqtt://127.0.0.1; uci set otm-bridge.main.node="Test Knoten/1"; uci commit otm-bridge
uci set otm-capture.main.interval=12; uci set otm-capture.main.buffer_kb=512; uci set otm-capture.main.reserve_mb=8; uci commit otm-capture
mkdir -p /var/state; touch /var/state/otm-bridge-time
service otm-bridge restart; service otm-capture restart
