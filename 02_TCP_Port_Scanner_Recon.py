import socket

hedef = "127.0.0.1"
portlar = (80, 443, 22, 21)

for port in portlar:

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    sonuc = s.connect_ex((hedef, port))


    if sonuc == 0:

        print(f"Port {port}: ACIK")
    else:
        print(f"Port {port}: KAPALI")

    s.close()
