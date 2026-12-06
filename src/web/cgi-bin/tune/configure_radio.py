#! /usr/bin/python3
import cgi, cgitb
import mmap
import os
import subprocess
import sys

# Create instance of FieldStorage
form = cgi.FieldStorage()

# Get data from fields
adc_freq_hz  = int(form.getvalue('adc_freq_hz'))
adc_freq_pinc = round(-adc_freq_hz * (2**27) / 125e6)
tune_freq_hz  = int(form.getvalue('tune_freq_hz'))
tune_freq_pinc = round(-tune_freq_hz * (2**27) / 125e6)
streaming = form.getvalue('streaming')

# set up mmap
fd = os.open("/dev/mem", os.O_RDWR | os.O_SYNC)
mem = mmap.mmap(fd, 4096, offset=0x43c00000)
os.close(fd)

# set phase increment
mem[:4] = adc_freq_pinc.to_bytes(4, 'little', signed=True)
mem[4:8] = tune_freq_pinc.to_bytes(4, 'little', signed=True)
if (streaming == "streaming"):
    mem[8:12] = (2).to_bytes(4, 'little')
else :
    mem[8:12] = (0).to_bytes(4, 'little')
    
# Send the result to the browser
print ("Content-type:text/html")
print()
print ("<html>")
print ('<head>')
print ("<title>Radio Configurator</title>")
print ('</head>')
print ('<body>')
print ("<h2>Radio Configurator</h2>")
print ("Setting up the radio now...")
print ("ADC Freq = %d, Tune Freq = %d" %(adc_freq_hz,tune_freq_hz))
if (streaming == "streaming"):
    print ("streaming is Enabled<br>")
else :
    print ("streaming is Disabled<br>")
print ('</body>')
print ('</html>')
