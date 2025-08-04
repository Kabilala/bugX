
# 🛡️ BugXRay

Outil automatisé de reconnaissance et scan de vulnérabilités pour les programmes Bug Bounty.

## 📦 Installation
```bash
pip install requests
go install github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest
go install github.com/projectdiscovery/httpx/cmd/httpx@latest
go install github.com/projectdiscovery/nuclei/v2/cmd/nuclei@latest
```

## ▶️ Utilisation
```bash
python bugxray.py
```

## 🧩 Fonctionnalités
- Recon (subfinder, httpx)
- Scan CVE (nuclei)
- Tests XSS / SQLi
- Détection de données sensibles
- Rapport automatique
