#!/bin/bash

### This file pings the router and collects data of these pings throughout the day. Compiles all pipelines together.

# Parameters:
# 1) time: how long to run the script for. If no time is specified, continuously run for the day.

time=0

# Check to see if the any parameters were specified.
if [ $# -eq 0 ]; then
    time=86400 # 1 day in seconds
else
    time=$1
fi

while [ $SECONDS -le $time ]; do

    # New entry for ping
    new_ping_time=$(date +%Y-%m-%d/%H:%M:%S)

    # Ping the router
    ping_output=$(ping 192.168.1.1)

    echo "$ping_output"
 
    # Save the data
    python data/save_data.py --ping_data "$ping_output" --ping_time "$new_ping_time"
done