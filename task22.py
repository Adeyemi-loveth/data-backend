##Task: Write a retry decorator with configurable attempts, delay, and exponential backoff
import time
import functools

def retry(attempts=3, delay=1, backoff=2, max_delay=30, exceptions=(Exception, )):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            current_delay = delay
            for attempt in range(1, attempts + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    if attempt == attempts:
                        raise e
                    
                    print(f"Attempt {attempt} failed: {e}. Retrying in {current_delay}s.... ")

                    time.sleep(current_delay)
                    current_delay = min(current_delay * backoff, max_delay)

            return None
        return wrapper
    return decorator

@retry(attempts=5, delay=2, backoff=3, exceptions=(ConnectionError, TimeoutError))
def fetch_api_data():
    pass

                