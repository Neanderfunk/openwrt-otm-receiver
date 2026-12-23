from lib import *
start(); subprocess.run("tar c -C apk . | "+" ".join(SSH)+" 'mkdir -p /tmp/a; tar x -C /tmp/a'",shell=True)
print(v("apk update >/dev/null 2>&1; apk add dosfstools e2fsprogs tcpdump-mini kmod-mac80211-hwsim hostapd-mini iw-full 2>&1|tail -1; apk add --allow-untrusted --force-overwrite /tmp/a/*.apk 2>&1 | tail -4; ls -l /usr/bin/otm-bridge /usr/sbin/otm-capture; rm -f /etc/uci-defaults/99-otm-setup",120))
hin(HIER+"/ini.sh","/etc/ini.sh")
print(v("sh /etc/ini.sh; sleep 40; ps w | grep 'otm-bridg[e] -f' | cut -c1-200; pgrep -f 'otm-capture ru[n]' | wc -l"))
print("== 1 ohne Stick"); print(v("otm-capture status; ls -l /tmp/otm-capture; grep -c otm-capture /proc/mounts; ls -A /var/run/otm-capture-usb; logread -e otm-capture | sed 's/.*otm-capture: //'"))
