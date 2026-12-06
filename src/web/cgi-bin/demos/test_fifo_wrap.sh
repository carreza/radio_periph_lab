#!/bin/bash
echo "Content-type: text/plain" # Tells the browser what kind of content to expect
echo "" # An empty line. Mandatory, if it is missed the page content will not load
killall stream_udp_data.py 
sleep 1
./test_fifo