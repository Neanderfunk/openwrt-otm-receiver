import subprocess,socket,time,sys,os
p=subprocess.Popen(["qemu-system-x86_64","-enable-kvm","-m","512","-smp","2","-display","none","-serial","unix:s.sock,server,nowait","-drive","file=o.img,format=raw,if=virtio","-netdev","user,id=n,hostfwd=tcp:127.0.0.1:2299-:22","-device","virtio-net,netdev=n","-pidfile","q.pid"],stdout=open("q.log","w"),stderr=subprocess.STDOUT)
time.sleep(22); s=socket.socket(socket.AF_UNIX); s.connect("s.sock"); s.settimeout(1)
def c(x,w=3):
    s.sendall((x+"\n").encode()); time.sleep(w)
    try: print(s.recv(65536).decode(errors="replace")[-600:])
    except Exception: pass
c("",2)
c("uci set network.lan.proto=dhcp; uci -q delete network.lan.ipaddr; uci -q delete network.wan; uci -q delete network.wan6; uci commit network; service network restart",6)
c("uci set firewall.@zone[0].input=ACCEPT; mkdir -p /etc/dropbear; echo '"+open("k.pub").read().strip()+"' > /etc/dropbear/authorized_keys; service dnsmasq stop; ip -4 a s br-lan",3)
