# 🛡️ Python Ad Blocker

A lightweight ad blocker built with **Python** and **mitmproxy** that blocks ads and tracking domains in real time. The project includes a web dashboard to monitor blocked requests, statistics, and logs.

---

## ✨ Features

- 🚫 Block ads using custom blocklists
- 🌐 HTTPS traffic interception with mitmproxy
- 📊 Dashboard to monitor blocked requests
- 📝 Request logging
- 💾 SQLite database for statistics
- ⚡ Fast domain matching
- 📋 Custom whitelist support
- 🔄 Ready for automatic blocklist updates

---

## 📂 Project Structure

```
Python-AdBlocker/
│
├── ad_blocker.py          # Main mitmproxy addon
├── dashboard.py           # FastAPI dashboard
├── database.py            # SQLite operations
├── logger.py              # Logging utility
├── updater.py             # Blocklist updater
├── config.py              # Configuration
│
├── block_list.txt         # Blocked domains
├── white_list.txt         # Whitelisted domains
│
├── data/
│   └── stats.db           # SQLite database
│
├── logs/
│   └── blocked.log        # Block logs
│
├── templates/
│   └── index.html
│
└── README.md
```

---

## 🛠️ Technologies

- Python 3.12+
- mitmproxy
- FastAPI
- SQLite
- Jinja2
- Uvicorn

---

## 📦 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Python-AdBlocker.git

cd Python-AdBlocker
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate it

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🚀 Usage

### 1. Start the dashboard

```bash
uvicorn dashboard:app --reload
```

Dashboard

```
http://127.0.0.1:8000
```

---

### 2. Run the proxy

```bash
mitmdump -s ad_blocker.py
```

Configure your browser proxy

```
Host : 127.0.0.1
Port : 8080
```

Install the mitmproxy certificate

```
http://mitm.it
```

---

## 📊 Dashboard

The dashboard displays

- Total blocked requests
- Top blocked domains
- Recent blocked requests
- Request logs

---

## 📁 Block List

Add domains to

```
block_list.txt
```

Example

```
doubleclick.net
googlesyndication.com
googleadservices.com
ads.yahoo.com
```

---

## ✅ Whitelist

Domains inside

```
white_list.txt
```

will never be blocked.

Example

```
youtube.com
googlevideo.com
ytimg.com
```

---

## 🗄️ Database

SQLite stores

- Domain
- URL
- HTTP Method
- Timestamp

---

## 📜 Logs

Every blocked request is stored in

```
logs/blocked.log
```

Example

```
[2026-07-24 16:33:53]

Domain:
doubleclick.net

URL:
https://doubleclick.net/ads
```

---

## 🔄 Future Improvements

- Automatic blocklist updates
- Multiple blocklist sources
- Custom filtering rules
- Regex-based blocking
- Block by URL path
- Export statistics to CSV
- Live dashboard updates
- Authentication
- Docker support
- Browser extension

---

## 📸 Screenshots

Add screenshots of

- Dashboard
- Blocked request log
- Proxy running
- Statistics page

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a new branch
3. Commit your changes
4. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License.

---

## ⭐ Support

If you found this project helpful, consider giving it a ⭐ on GitHub.