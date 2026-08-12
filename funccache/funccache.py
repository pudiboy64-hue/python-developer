import functools
import time
@functools.lru_cache(maxsize=None)
def new(n):
    time.sleep(5)
    return n*5
new(20)
print("this is sleep after the excution")
new(20)
print("this is sleep after the excution")