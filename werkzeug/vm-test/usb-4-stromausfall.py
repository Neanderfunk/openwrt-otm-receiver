from lib import *
L=";logread -e otm-capture | sed 's/.*otm-capture: /  log: /' | tail -4"
v("service otm-capture stop; sleep 26"); langsam("vfat",30000)
v("(otm-capture flush) >/dev/null 2>&1 </dev/null &"); m=bis_mount(); time.sleep(4); a=v("ls /tmp/otm-capture-usb/otm-capture/*/ | tail -2")
os.kill(int(open("q.pid").read()),signal.SIGKILL); time.sleep(1); start("vfat")
print("Stromausfall im Schreiben, Mount",m,a.split()); print(v("service otm-capture stop; echo schmutzig $(dd if=/dev/sda1 bs=1 skip=65 count=1 2>/dev/null | hexdump -e '1/1 \"%d\"'); sh /etc/ini.sh >/dev/null 2>&1; service otm-capture stop; sleep 14; otm-capture flush; echo rc $?;"+CHK+L),flush=True)
