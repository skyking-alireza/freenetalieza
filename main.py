# main.py
from mitmproxy.tools.main import mitmdump
import sys

if __name__ == "__main__":
    # معادل همان دستور mitmdump --mode regular --listen-port 8080
    sys.argv = ["mitmdump", "--mode", "regular", "--listen-port", "8080"]
    mitmdump()
