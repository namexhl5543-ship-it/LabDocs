from functools import wraps
from time import perf_counter


def timer(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        start = perf_counter()

        try:
            return func(*args, **kwargs)

        finally:
            elapsed = perf_counter() - start

            print(
                f"[性能统计] "
                f"{func.__name__} "
                f"耗时：{elapsed:.4f} 秒"
            )

    return wrapper
