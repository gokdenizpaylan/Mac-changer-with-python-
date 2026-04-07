#!/usr/bin/env python3
import subprocess
import argparse
import re
import os
import sys
import random

def is_valid_mac(mac):
    return re.match(r"^([0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}$", mac)

def get_arguments():
    parser = argparse.ArgumentParser(description="professional mac changer app")
    parser.add_argument("-i", "--interface", dest="interface", help="interface name example(eth0, wlan0)")
    parser.add_argument("-m", "--mac", dest="new_mac", help="new mac address example(00:11:22:33:44:55)")
    parser.add_argument("-r", "--random", dest="random_mac", action="store_true", help="generate random mac address")
    args = parser.parse_args()

    if not args.interface:
        parser.error("required interface name example(eth0, wlan0)")

    if not args.new_mac and not args.random_mac:
        parser.error("provide new mac address with -m or use -r for random mac")

    if args.new_mac and not is_valid_mac(args.new_mac):
        parser.error("invalid mac address format!")

    return args

def generate_random_mac():
    return "02:%02x:%02x:%02x:%02x:%02x" % tuple(random.randint(0, 255) for _ in range(5))

def change_mac(interface, new_mac):
    print(f"[+] Changing {interface} MAC address to {new_mac}")
    try:
        subprocess.run(["ip", "link", "set", "dev", interface, "down"], check=True)
        subprocess.run(["ip", "link", "set", "dev", interface, "address", new_mac], check=True)
        subprocess.run(["ip", "link", "set", "dev", interface, "up"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"[-] Error changing MAC: {e}")
        sys.exit(1)

def get_current_mac(interface):
    try:
        result = subprocess.check_output(["ip", "link", "show", interface]).decode("utf-8")
    except subprocess.CalledProcessError:
        print("[-] Interface not found!")
        return None

    mac_search = re.search(r"([0-9a-fA-F]{2}:){5}[0-9a-fA-F]{2}", result)
    if mac_search:
        return mac_search.group(0)
    else:
        print("[-] MAC address not found!")
        return None

if os.geteuid() != 0:
    print("[-] This script must be run as root!")
    sys.exit(1)

args = get_arguments()

current_mac = get_current_mac(args.interface)
if current_mac:
    print(f"[*] Current MAC address: {current_mac}")

if args.random_mac:
    new_mac = generate_random_mac()
else:
    new_mac = args.new_mac

change_mac(args.interface, new_mac)

updated_mac = get_current_mac(args.interface)
if updated_mac == new_mac:
    print(f"[+] MAC address successfully changed to: {updated_mac}")
else:
    print("[-] Failed to change MAC address.")