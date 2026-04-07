# Professional MAC Changer

A simple, secure, and professional Python script to change the MAC address of network interfaces on Linux systems. 

This tool was developed as part of a cybersecurity learning journey and includes built-in verification to ensure the MAC address was successfully changed.

## Features
* **Easy to Use:** Command-line interface with clear arguments.
* **Verification System:** Uses Regular Expressions (Regex) to read and verify if the MAC address was actually changed.
* **Secure Execution:** Prevents shell injection attacks by passing commands as lists using the `subprocess` module.
* **Error Handling:** Gracefully handles invalid interfaces or missing arguments.

## Prerequisites
* A Linux-based Operating System (Kali Linux, Ubuntu, Debian, etc.)
* Python 3.x installed
* Root (sudo) privileges (required to change network interfaces)
* `net-tools` package (specifically the `ifconfig` command)

