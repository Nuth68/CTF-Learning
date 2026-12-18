from pwn import *

HOST = "xebec.cylabacademy.net"
PORT = 10735

p = remote(HOST, PORT)

print(p.recvrepeat(1).decode(errors="replace"))

p.interactive()