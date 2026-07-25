import requests 
from config import BLOCK_LIST_URL

output_file = "block_list.txt"


def update_blocklist():
    print("Downloading latest blocklist...")
    res = requests.get(BLOCK_LIST_URL["hagezi"], timeout=30)
    res.raise_for_status()

    domains = set()
    for line in res.text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue

        domains.add(line.lower())

    with open(output_file, "w", encoding="utf-8") as f:
        for domain in sorted(domains):
            f.write(domain + "\n")

    print(f"Downloaded {len(domains)} domains.")

update_blocklist()