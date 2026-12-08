#!/usr/bin/env python3
# dts.py
#
# Date-Time-Spam - CLI util that displays the DATE and TIME (in 24-hour format) on a cleared screen.
#
# Version:    0.0v
# Author:     dlsnansk
# License:    SL-00


import datetime as dt
import time as t
import sys, os

nv='\033[?25l'
v='\033[?25h'


def cl():
  os.system('cls'if os.name=='nt'else 'clear')


def main():
  cl()

  while True:
    now=dt.datetime.now().strftime('[ %H:%M:%S ] - [ %d.%m.%Y ]')
    print(f'{nv}{now}', end='\r')

try:
  main()
except KeyboardInterrupt:
  print(f'\n{v}[DTS] has been stopped...\n')
except Exception as e:
  print(f'\n{v}[ERROR] -> [{e}]\n')
