#! /usr/bin/python3
import cgi, cgitb
import os
import socket
import sys
import time

os.system("killall stream_udp_data.py")

# Create instance of FieldStorage
form = cgi.FieldStorage()

# Get data from fields
udp_ip = str(form.getvalue('udp_ip'))
num_packets = int(form.getvalue('num_packets'))

udp_port = 25344
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

counter = 0

for i in range(int(num_packets)):
    # 256 samples per message, two 16-bit samples (4 bytes) = 1024 bytes
    message = counter.to_bytes(4, "little") + os.urandom(1024)
    sock.sendto(message, (udp_ip, udp_port))
    counter += 1
    #if (i == 0):
    #    print(f"first packet: {message.hex(' ')}")
    # 256 samples / (48.818k samples / sec) = 0.00524 seconds between messages
    time.sleep(0.00524)

#print(f"final packet: {message.hex(' ')}")

# Send the result to the browser
print ("Content-type:text/html")
print()
print ("<html>")
print ('<head>')
print ("<title>Milestone 1: UDP Packet Sending</title>")
print ('</head>')
print ('<body>')
print ("<h2>Milestone 1: UDP Packet Sending</h2>")
print(f"sent {num_packets} packet(s) to {udp_ip} on port {udp_port}")
print ('</body>')
print ('</html>')