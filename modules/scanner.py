
import subprocess

def run_nuclei(hosts):
    print("[+] Scan nuclei (templates par défaut)")
    hosts_input = "\n".join(hosts)
    result = subprocess.run(["nuclei", "-silent"], input=hosts_input.encode(), capture_output=True)
    return result.stdout.decode().splitlines()

def run_paramspider(domain):
    print("[+] Lancement de ParamSpider")
    return [f"https://{domain}/search?q=test", f"https://{domain}/page.php?id=1"]
