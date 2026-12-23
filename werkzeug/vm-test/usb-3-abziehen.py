from lib import *
L=";logread -e otm-capture | sed 's/.*otm-capture: /  log: /' | tail -4"
try: v("echo ok",5)
except Exception: pass
if v("echo ok",5)!="ok": start()
raus(); v("service otm-capture stop; sh /etc/ini.sh >/dev/null 2>&1; service otm-capture stop; sleep 26")
print("Abziehen im Schreiben"); langsam("vfat",30000)
v("(otm-capture flush; echo $? > /tmp/rc) >/dev/null 2>&1 </dev/null &"); m=bis_mount(); time.sleep(1.5)
a=v("ls /tmp/otm-capture/*.pcap | wc -l; ls /tmp/otm-capture-usb/otm-capture/*/*.tmp"); raus(); time.sleep(6)
print("Mount",m,"vorher",a.split(),"nachher",v("ls /tmp/otm-capture/*.pcap | wc -l; echo rc $(cat /tmp/rc); echo mounts $(grep -c capture-usb /proc/mounts) im Mountpunkt $(ls -A /tmp/otm-capture-usb | wc -l) sperre $(ls -d /var/lock/otm-capture 2>/dev/null)"+L),flush=True)
rein("vfat"); print(v("otm-capture flush; echo rc $?;"+CHK+L),flush=True); raus()
