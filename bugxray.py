
from modules import recon, scanner, exploit, report

def main():
    print("\n🔍 BugXRay - Pentest Automation Tool")
    target = input("🎯 Entrez le nom de domaine cible (ex: target.com): ").strip()

    print("\n[1] 🔎 Reconnaissance...")
    subdomains = recon.run_subfinder(target)
    alive_hosts = recon.run_httpx(subdomains)

    print("\n[2] 🚨 Scan des vulnérabilités...")
    nuclei_results = scanner.run_nuclei(alive_hosts)
    params = scanner.run_paramspider(target)

    print("\n[3] 💥 Tests d'exploitation...")
    xss_results = exploit.test_xss(params)
    sqli_results = exploit.test_sqli(params)
    leaks = exploit.search_sensitive_data(alive_hosts)

    print("\n[4] 📝 Génération du rapport...")
    report.generate({
        "target": target,
        "subdomains": subdomains,
        "alive_hosts": alive_hosts,
        "nuclei": nuclei_results,
        "xss": xss_results,
        "sqli": sqli_results,
        "leaks": leaks
    })

    print("\n✅ Analyse terminée. Rapport généré dans 'report.md'.")

if __name__ == "__main__":
    main()
