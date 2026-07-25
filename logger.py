from datetime import datetime

LOG_FILE = "logs/blocked.log"


def write_log(domain, url):

    with open(LOG_FILE, "a", encoding="utf-8") as f:

        f.write(
            f"[{datetime.now()}] BLOCKED\n"
            f"Domain : {domain}\n"
            f"URL    : {url}\n\n"
        )