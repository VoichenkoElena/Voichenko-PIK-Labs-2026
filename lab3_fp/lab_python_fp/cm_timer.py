import time
from contextlib import contextmanager

class cm_timer_1:
    def __enter__(self):
        self.start = time.time()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"time: {time.time() - self.start:.1f}")

@contextmanager
def cm_timer_2():
    start = time.time()
    yield
    print(f"time: {time.time() - start:.1f}")

if __name__ == '__main__':
    print("Тест таймера 1 (ждем 1.5 сек):")
    with cm_timer_1():
        time.sleep(1.5)
        
    print("\nТест таймера 2 (ждем 0.5 сек):")
    with cm_timer_2():
        time.sleep(0.5)