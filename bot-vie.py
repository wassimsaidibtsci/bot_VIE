import requests
from bs4 import BeautifulSoup
import smtplib
from email.mime.text import MIMEText
import time
import os

EMAIL = "wassim.saidi.btsci@gmail.com"
PASSWORD = "Ipif zdgą dpba awzj"
TO_EMAIL = "wassim.saidi.btsci@gmail.com"

URL = "https://www.civiweb.com/FR/offre-liste.aspx"
SEEN_FILE = "seen_offres.txt"

PAYS = [
    "singapour", "singapore",
    "canada",
    "emirats", "uae", "dubai", "abu dhabi"
]

METIERS = [
    "business", "business developer", "sales", "commercial",
    "export", "import", "logistique", "supply chain",
    "achat", "acheteur", "procurement", "buyer",
    "marketing", "international trade"
]

HEADERS = {"User-Agent": "Mozilla/5.0"}

def send_email(subject, body):
    msg = MIMEText(body, "plain", "utf-8")
    msg["Subject"] = subject
    msg["From"] = EMAIL
    msg["To"] = TO_EMAIL

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(EMAIL, PASSWORD)
        server.send_message(msg)

def load_seen():
    if not os.path.exists(SEEN_FILE):
        return set()
    with open(SEEN_FILE, "r") as f:
        return set(f.read().splitlines())

def save_seen(seen):
    with open(SEEN_FILE, "w") as f:
        for x in seen:
            f.write(x + "\n")

def check_offres():
    seen = load_seen()

    try:
        r = requests.get(URL, headers=HEADERS, timeout=10)
        r.raise_for_status()
    except:
        return

    soup = BeautifulSoup(r.text, "html.parser")
    offres = soup.find_all("a", class_="lienOffre")

    for o in offres:
        titre = o.text.strip().lower()
        lien = "https://www.civiweb.com" + o.get("href")

        if lien in seen:
            continue

        if any(p in titre for p in PAYS) or any(m in titre for m in METIERS):
            send_email("Nouvelle offre VIE", o.text.strip() + "\n" + lien)
            seen.add(lien)

    save_seen(seen)

while True:
    check_offres()
    time.sleep(600)
