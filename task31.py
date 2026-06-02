##Write a class-based decorator with __init__ and __call__. Implement configurable rate limiting
import time
from functools import wraps
class RateLimiter:
    def __init__(self, max_calls, period):
        self.max_calls = max_calls
        self.period = period
        self.calls = 0
        self.last_reset = time.time()

    def __call__(self, func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            now = time.time()
            if now - self.last_reset > self.period:
                self.calls = 0
                self.last_reset = now
            
            if self.calls < self.max_calls:
                self.calls += 1
                return func(*args, **kwargs)
            else:
                raise Exception(f"Rate limit exceeded:{self.max_calls} calls per {self.period}s")
        return wrapper
@RateLimiter(max_calls=3, period=10)
def fetch_data():
    print("fetching data.....")
for i in range(5):
    try:
        fetch_data()
    except Exception as e:
        print(e)


    
