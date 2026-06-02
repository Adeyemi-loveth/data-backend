##Write a logging decorator that prints function name, args, return value, and execution time

import time
import logging
from functools import wraps

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def log_function_details(func):
    
    @wraps(func)
    def wrapper(*args, **kwargs):
        
        func_name = func.__name__
      
        all_args = [repr(arg) for arg in args] + [f"{k}={repr(v)}" for k, v in kwargs.items()]
        args_str = ', '.join(all_args)
        
        logger.info(f"Calling '{func_name}' with args: ({args_str})")

        start_time = time.perf_counter()
        result = func(*args, **kwargs) 
        end_time = time.perf_counter()

        execution_time = end_time - start_time

        
        logger.info(f"Function '{func_name}' returned: {repr(result)}")
        logger.info(f"Function '{func_name}' took {execution_time:.4f} seconds to execute")
        
        return result
    return wrapper



@log_function_details
def example_function(a, b, c=1, *args, **kwargs):
    
    time.sleep(0.1) 
    return a + b + c + sum(args) + sum(kwargs.values())

@log_function_details
def another_function(x, y):
  
    return x * y

if __name__ == "__main__":
    print("--- Calling example_function ---")
    result1 = example_function(1, 2, 3, 4, 5, key1=6, key2=7)
    print(f"Result of example_function: {result1}\n")

    print("--- Calling another_function ---")
    result2 = another_function(10, 20)
    print(f"Result of another_function: {result2}")

