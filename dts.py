#!/usr/bin/env python3
# dts.py
#
# DateTimeSpam - CLI tool is designed to display the DATE and TIME (in 24H format) on a clean screen.
#
# Version:    0.0v
# Author:     dlsnansk
# License:    SL-00


# import keyboard as k
import datetime as dt
import time as t
import sys, os

nv='\033[?25l'
v='\033[?25h'

def cl():
    os.system('cls'if os.name=='nt'else'clear')


def main():
    while True:
        # YOU can add ESC and Ctrl+C check
        # clear screen if user write or press something
        
        now=dt.datetime.now().strftime('[ %H:%M:%S ] - [ %d.%m.%Y ]')
        print(f'{nv}{now}', end='\r')

try:
    main()
except KeyboardInterrupt:
    print(f'{v}DTS has been stopped... ')
except Exception as e:
    print(f'{v}[ERROR] -> {e}')