import subprocess

class H_Recon:
    def nmap(self, target, options="-A"):
        """Run nmap scan on the target."""
        cmd = ["nmap", options, target]
        result = subprocess.run(cmd, capture_output=True, text=True)
        return result.stdout

    def curl(self, url, options=""):
        """Fetch a URL using curl."""
        cmd = ["curl"] + options.split() + [url]
        result = subprocess.run(cmd, capture_output=True, text=True)
        return result.stdout

    def ipchanger(self, interface="eth0"):
        """Change IP address (example: renew DHCP lease)."""
        cmd = ["sudo", "dhclient", "-r", interface]
        subprocess.run(cmd, capture_output=True, text=True)
        cmd = ["sudo", "dhclient", interface]
        result = subprocess.run(cmd, capture_output=True, text=True)
        return result.stdout

    def dirbuster(self, url, wordlist="/usr/share/wordlists/dirb/common.txt"):
        """Run a simple directory brute-force using dirb."""
        cmd = ["dirb", url, wordlist]
        result = subprocess.run(cmd, capture_output=True, text=True)
        return result.stdout