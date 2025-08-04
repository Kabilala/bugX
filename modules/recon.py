
import subprocess

def run_subfinder(domain):
    print(f"[+] Subfinder sur {domain}")
    output = subprocess.getoutput(f"subfinder -d {domain} -silent")
    return output.splitlines()

def run_httpx(subdomains):
    print("[+] Vérification des hôtes actifs avec httpx")
    subdomains_input = "\n".join(subdomains)
    result = subprocess.run(["httpx", "-silent"], input=subdomains_input.encode(), capture_output=True)
    return result.stdout.decode().splitlines()
