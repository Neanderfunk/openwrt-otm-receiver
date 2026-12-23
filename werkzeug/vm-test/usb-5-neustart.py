from lib import *
start("vfat"); 
P=REPO+"/feed/utils/otm-capture-usb/files/"
hin(P+"otm-capture","/usr/sbin/otm-capture"); hin(P+"otm-capture.init","/etc/init.d/otm-capture")
print(v("service otm-capture enable; ls /etc/rc.d | grep -E 'capture|bridge'; sh /etc/ini.sh >/dev/null 2>&1; sleep 1; s=$(cut -d. -f1 /proc/uptime); service otm-capture stop; while pgrep -f 'otm-capture ru[n]' >/dev/null; do sleep 1; done; echo beendet nach $(($(cut -d. -f1 /proc/uptime)-s)) s; service otm-capture start; sleep 14; ls /tmp/otm-capture; date"),flush=True)
subprocess.Popen(SSH+["reboot"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(12)
for i in range(20):
    time.sleep(1)
    try:
        if v("echo ok",4)=="ok": break
    except Exception: pass
print(v("service otm-capture stop; uptime;echo schmutzig $(dd if=/dev/sda1 bs=1 skip=65 count=1 2>/dev/null | hexdump -e '1/1 \"%d\"');"+CHK+"; mount -t vfat -o ro /dev/sda1 /tmp/k; ls /tmp/k/otm-capture/2* | tail -4; umount /tmp/k"))
