#!/bin/bash
echo "Content-type: text/html" # Tells the browser what kind of content to expect
echo "" # An empty line. Mandatory, if it is missed the page content will not load
killall stream_udp_data.py 
udp_ip=${QUERY_STRING#udp_ip=}
echo "<p><em>"
echo "loading PL...<br>"
fpgautil -b design_1_wrapper.bit.bin
echo "</p></em><p>"
echo "configuring Codec...<br>"
./configure_codec.sh
echo "</p>"
nohup ./stream_udp_data.py "$udp_ip" > /dev/null 2>&1 < /dev/null &
echo "starting UDP Streamer Program...<br>"
echo "<p><em>All Done!</em></p>" 
