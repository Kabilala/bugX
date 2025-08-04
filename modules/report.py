
def generate(data):
    with open("report.md", "w") as f:
        f.write(f"# 📋 Rapport BugXRay - {data['target']}\n\n")

        f.write("## 🧭 Subdomains détectés\n")
        for sub in data['subdomains']:
            f.write(f"- {sub}\n")
        f.write("\n")

        f.write("## 🔥 Hosts actifs\n")
        for host in data['alive_hosts']:
            f.write(f"- {host}\n")
        f.write("\n")

        f.write("## 🚨 Vulnérabilités Nuclei\n")
        for vuln in data['nuclei']:
            f.write(f"- {vuln}\n")
        f.write("\n")

        f.write("## 🧨 XSS détectés\n")
        for x in data['xss']:
            f.write(f"- {x}\n")
        f.write("\n")

        f.write("## 💣 SQLi détectés\n")
        for s in data['sqli']:
            f.write(f"- {s}\n")
        f.write("\n")

        f.write("## 🔐 Données sensibles trouvées\n")
        for leak in data['leaks']:
            f.write(f"- {leak}\n")
        f.write("\n")

        f.write("---\nRapport généré automatiquement par BugXRay.\n")
