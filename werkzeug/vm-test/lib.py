# Gemeinsames fuer die USB-Tests, siehe LIESMICH.md. Arbeitsverzeichnis: das der VM.
import subprocess,time,socket,os,signal,sys
HIER=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.dirname(os.path.dirname(HIER))
SSH="ssh -q -p 2299 -i k -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null root@127.0.0.1".split()
def v(c,t=60):
    r=subprocess.run(SSH+[c],capture_output=True,text=True,timeout=t); return (r.stdout+r.stderr).strip()
def mon(c):
    s=socket.socket(socket.AF_UNIX); s.connect("m.sock"); time.sleep(.3); s.sendall((c+"\n").encode()); time.sleep(.6); s.close()
def rein(f): mon(f"drive_add 0 if=none,id=d,file={f}.img,format=raw,cache=writethrough"); mon("device_add usb-storage,id=u,drive=d,bus=x.0"); time.sleep(4)
def raus(): mon("device_del u"); time.sleep(2)
def start(stick=None):
    if os.path.exists("m.sock"): os.remove("m.sock")
    c="qemu-system-x86_64 -enable-kvm -m 512 -smp 2 -display none -serial none -monitor unix:m.sock,server,nowait -drive file=o.img,format=raw,if=virtio -netdev user,id=n,hostfwd=tcp:127.0.0.1:2299-:22 -device virtio-net,netdev=n -device qemu-xhci,id=x -pidfile q.pid"
    if stick: c+=f" -drive if=none,id=d,file={stick}.img,format=raw,cache=writethrough -device usb-storage,id=u,drive=d,bus=x.0"
    subprocess.Popen(c.split(),stdout=open("q.log","w"),stderr=subprocess.STDOUT,start_new_session=True)
    for i in range(40):
        time.sleep(1)
        try:
            if v("echo ok",4)=="ok": return
        except Exception: pass
def hin(datei,ziel):
    subprocess.run(SSH+[f"cat > {ziel}; chmod 755 {ziel}"],stdin=open(datei),check=True)
# Pruefung zaehlt leere und unlesbare Dateien ausdruecklich
CHK="D=$(ls /dev/sd*1 | tail -1); echo fsck: $(fsck.fat -n $D 2>&1 | grep -vE '^fsck.fat|Leaving|^/dev' | tr '\\n' ' ' | cut -c1-200); mkdir -p /tmp/k; mount -t vfat -o ro $D /tmp/k; echo Wurzel: $(ls /tmp/k); g=0;l=0;k=0; for f in $(find /tmp/k/otm-capture -name '*.pcap'); do if [ ! -s $f ]; then l=$((l+1)); elif tcpdump -r $f 2>&1 >/dev/null | grep -qE 'truncated|bad|unknown'; then k=$((k+1)); else g=$((g+1)); fi; done; echo gut $g leer $l kaputt $k tmp $(find /tmp/k -name '*.tmp' | wc -l); umount /tmp/k"
def langsam(f,b): mon(f"drive_add 0 if=none,id=d,file={f}.img,format=raw,cache=writethrough,throttling.bps-write={b}"); mon("device_add usb-storage,id=u,drive=d,bus=x.0"); time.sleep(3)
def bis_mount():
    for i in range(100):
        if v("grep -c 'capture-usb vfat rw' /proc/mounts",10)=="1": return True
        time.sleep(.1)
