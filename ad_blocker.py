from mitmproxy import http
from dataBase import save_block, init_table
from logger import write_log

# block_list = {
#     "doubleclick.net",
#     "googlesyndication.com",
#     "googleadservices.com",
#     "ads.yahoo.com",
# }
init_table()

f = open("block_list.txt", "r")
block_list = [line.strip() for line in f]
# print(block_list)

# with open("white_list.txt", "r") as f:
#     white_list = [line.strip() for line in f]

# print(white_list)

def request(flow: http.HTTPFlow):
    host = flow.request.pretty_host

    for domain in block_list:
        if domain in host:
            save_block(
                host,
                flow.request.pretty_url,
                flow.request.method
            )
            write_log(
                host,
                flow.request.pretty_url
            )
            print(f"Blocked: {host}")
            flow.response = http.Response.make(
                403,
                b"Blocked by Python AdBlocker",
                {"Content-Type": "text/plain"},
            )
            return


