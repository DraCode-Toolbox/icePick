import os
import subprocess

class Nmapper():
    def __init__(self):
        pass

    def nmap_scan(self, target):
        os.system(f"nmap -A {target}")
        
        return f"Nmap scan results for {target}"

    def port_scan(self, target, ports):
        return f"Port scan results for {target} on ports {ports}"