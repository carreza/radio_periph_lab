#! /usr/bin/python3
import os
import mmap
import socket
import sys

#define FIFO_OCCUPANCY 7 = 28
#define FIFO_DATA 8 = 32

udp_ip = sys.argv[1]
udp_port = 25344
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# set up mmap
fd = os.open("/dev/mem", os.O_RDWR | os.O_SYNC)
mem = mmap.mmap(fd, 4096, offset=0x43c10000)
os.close(fd)

payload = b''
sample_counter = 0
counter = 0
while (True):
    occupancy = int.from_bytes(mem[28:32], "little")
    if occupancy > 0:
        payload += mem[32:36]
        sample_counter += 1
        if (sample_counter > 255):
          message = counter.to_bytes(4, "little") + payload
          sock.sendto(message, (udp_ip, udp_port))
          payload = b''
          sample_counter = 0
          counter += 1