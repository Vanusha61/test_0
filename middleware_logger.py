import functools
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger("MiddlewareLogger")

def log_calls(service_name):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            arg_names = func.__code__.co_varnames[:func.__code__.co_argcount]
            arg_dict = {**dict(zip(arg_names, args)), **kwargs}
            
            logger.info(f"[{service_name}] Calling {func.__name__} with args: {arg_dict}")
            try:
                result = func(*args, **kwargs)
                logger.info(f"[{service_name}] {func.__name__} succeeded. Result: {result}")
                return result
            except (ValueError, KeyError) as e:
                logger.error(f"[{service_name}] {func.__name__} raised {type(e).__name__}: {e}")
                raise
        return wrapper
    return decorator