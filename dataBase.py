import sqlite3
import datetime

def connect_db():
    return sqlite3.connect("./data/stats.db")

def init_table():
    conn = connect_db()
    cursor = conn.cursor()
    print("Data Base Connect Successfully!")

    cursor.execute("""
        create table if not exists blocked_rq(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        url TEXT,
        method TEXT,
        domain TEXT,
        time TEXT
        )
    """)

    conn.commit()
    conn.close()

def save_block(domain, url, method):
    conn = connect_db()
    cursor = conn.cursor()
    current_time = datetime.datetime.now().strftime("%d-%m-%y %H:%M:%S")
    cursor.execute("""
    insert into blocked_rq(domain, url, method, time)
    values (?, ?, ?, ?) 
""", (domain, url, method, current_time))
    conn.commit()
    conn.close()

def total_blocks():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("select count(*) from blocked_rq")

    total = cursor.fetchone()[0]
    conn.close()
    return total


def latest_blocks(limit=20):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    select domain,url,time
    from blocked_rq
    order by id desc
    limit ?
    """, (limit,))

    rows = cursor.fetchall()

    conn.close()

    return rows

def top_domain(limit=10):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    select domain, count(*) as total from blocked_rq
    group by domain
    order by total desc
    limit ?
""", (limit,))
    data = cursor.fetchall()
    conn.close()

    return data