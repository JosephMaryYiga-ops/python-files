import time
def progress_bar(total):
    for i in range(total + 1):
        bar = '@' * i + '?' * (total - i)