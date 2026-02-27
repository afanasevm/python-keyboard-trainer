import os
import shutil
import time
from config import stats_path
def read_files_in_directory(directory):
    files = os.listdir(directory)
    return files

def copy_file_in_directory(file, directory):
    shutil.copy(file, directory)

def read_file_lines(file_path):
    with open(file_path, 'r') as file:
        lines = [line.strip() for line in file.readlines()]
        return lines

def validation_line(line, self):
    def validate(text_input):
        self.quantity_of_symbols += 1
        if text_input == line[:len(text_input)]:
            return True
        self.quantity_of_mistakes += 1
        return False
    return validate

def get_stats():
    stats = []
    with open(stats_path, 'r') as file:
        for line in file:
            number = float(line.strip())
            stats.append(number)
    return stats

def update_stats(time, symbols, mistakes):
    stats = get_stats()
    new_stats = [stats[0] + time, stats[1] + symbols, stats[2] + mistakes]

    if (new_stats[0] != 0):
        new_stats.append(new_stats[1] * 60 / new_stats[0])
    else:
        new_stats.append(0)

    if (new_stats[1] != 0):
        new_stats.append(new_stats[2] / new_stats[1] * 100)
    else:
        new_stats.append(0)

    with open(stats_path, 'w') as file:
        for i in range(5):
            file.write(str(new_stats[i]) + '\n')

def reset_stats():
    with open(stats_path, 'w') as file:
        for _ in range(5):
            file.write('0\n')

def get_time():
    return time.time()