import time


def timer(label="Done"):
    start = time.time()
    yield
    print(f"{label}: {time.time()-start:.2f}s")


def ok(msg):
    print(f"\033[32m✓ {msg}\033[0m")


def info(msg):
    print(f"\033[34mℹ {msg}\033[0m")
