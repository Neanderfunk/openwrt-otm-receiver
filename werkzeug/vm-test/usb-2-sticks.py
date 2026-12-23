from lib import *
L="logread -e otm-capture | sed 's/.*otm-capture: /  log: /' | tail -4"
print("== vorbereiten"); v("service otm-capture stop")
for f in ("vfat","klein"):
    rein(f); print(v("D=$(ls /sys/block | grep '^sd'); mkfs.fat -I -F 32 /dev/$D | tail -1; sync")); 
    if f=="klein": v("D=$(ls /dev/sd* | tail -1); mkdir -p /tmp/k; mount -t vfat $D /tmp/k; mkdir -p /tmp/k/otm-capture/2026-12-01 /tmp/k/otm-capture/2026-12-02 /tmp/k/Fotos; for i in 1 2 3; do for t in 1 2; do dd if=/dev/zero of=/tmp/k/otm-capture/2026-12-0$t/2026120$t-00000$i-a.pcap bs=1M count=9 2>/dev/null; done; done; echo x > /tmp/k/Fotos/bild.jpg; df -k /tmp/k | tail -1; sync; umount /tmp/k")
    raus()
rein("ext"); v("D=$(ls /sys/block | grep '^sd'); mkfs.ext4 -qF /dev/$D; sync"); raus()
v("service otm-capture start")
print("== 7 Stick mit ext4"); rein("ext"); time.sleep(62); print(v(L+"; ls /tmp/otm-capture | wc -l")); raus()
print("== 2 FAT-Stick"); rein("vfat"); time.sleep(62)
print(v("grep -c capture-usb /proc/mounts; ls /tmp/otm-capture; D=$(ls /dev/sd* | tail -1); fsck.fat -n $D | tail -2; mkdir -p /tmp/k; mount -t vfat -o ro $D /tmp/k; ls /tmp/k; find /tmp/k -type f | sort | head; n=0; for f in $(find /tmp/k -name '*.pcap'); do c=$(tcpdump -r $f 2>/dev/null | wc -l); n=$((n+c)); done; echo Frames $n; umount /tmp/k; dmesg | grep -i fat-fs | tail -2;"+L))
raus()
print("== 4 voller Stick"); rein("klein"); time.sleep(45)
print(v("D=$(ls /dev/sd* | tail -1); mount -t vfat -o ro $D /tmp/k; find /tmp/k -type f | sort | sed 's#/tmp/k/##' | head -12; df -k /tmp/k | tail -1; umount /tmp/k;"+L))
raus()
