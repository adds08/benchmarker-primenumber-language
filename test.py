import time
import sys

number = int(sys.argv[1]) if len(sys.argv) > 1 else 5000

def compute_prime1(count):
    for i in range(2, count + 1):
        non_reminder_count = 2
        for j in range(3, i):
            if i % j == 0:
                non_reminder_count += 1
                break
        if non_reminder_count == 2:
            pass  # It's a prime

def compute_prime2(count):
    for i in range(3, count + 1, 2):
        non_reminder_count = 2
        for j in range(3, i, 2):
            if i % j == 0:
                non_reminder_count += 1
                break
        if non_reminder_count == 2:
            pass  # It's a prime

# Timing compute_prime1
start = time.perf_counter()
compute_prime1(number)
end = time.perf_counter()
t1 = end-start
# Timing compute_prime2
start = time.perf_counter()
compute_prime2(number)
end = time.perf_counter()
t2 = end-start
print(f"computePrime1={t1 *1000}, computePrime2={t2 * 1000}")

