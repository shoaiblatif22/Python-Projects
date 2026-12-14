import argparse
from collections import Counter
from datetime import datetime
import re


class AnalyseFile:
    LINE_RE = re.compile(
    r'^(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) '
    r'(?P<level>DEBUG|INFO|WARNING|ERROR|CRITICAL) '
    r'(?P<message>.*)$'
)
    def __init__(self, file_path, log, timestamp, keyword):
        self._file_path = file_path
        self._log = log
        self._timestamp = timestamp
        self._keyword = keyword
        self._alf = self.analyse_log_file()
    

    def analyse_log_file(self):
        recorded_log_lines = []
        malformed_log_lines = 0
    
        with open(self._file_path, 'r', encoding='utf8') as file:
            for line in file:
                match = self.LINE_RE.match(line)
                if not match:
                    malformed_log_lines += 1
                    continue

                record = match.groupdict()

                try:
                    datetime.strptime(record['timestamp'], '%Y-%m-%d %H:%M:%S')
                except ValueError:
                    malformed_log_lines += 1
                    continue

                recorded_log_lines.append(record)
                if self._matches(record):
                    print(line.strip())

        return recorded_log_lines, malformed_log_lines
    
    def _matches(self, record):
        if self._log and record['level'] != self._log.upper():
            return False
        if self._timestamp and not record['timestamp'].startswith(self._timestamp):
            return False
        if self._keyword and not re.search(rf'\b{re.escape(self._keyword)}\b', record['message'], re.I):
            return False
        return True

def create_file_summary(records, malformed):
    print()
    print(f"Lines read:  {len(records) + malformed}")
    print(f"Parsed:      {len(records)}")
    print(f"Malformed:   {malformed}")

    if records:
        timestamps = [record['timestamp'] for record in records]
        print(f"First entry: {min(timestamps)}")
        print(f"Last entry:  {max(timestamps)}")

    print("Count per level:")
    levels = Counter(record['level'] for record in records)
    for level, count in levels.most_common():
        print(f"  {level}: {count}")


def main():
    parser = argparse.ArgumentParser(description='CLI')
    parser.add_argument('-f', '--file', help='Filename')
    parser.add_argument('-l', '--log', help='Add in a specific log i.e WARNING, ERROR, INFO')
    parser.add_argument('-t', '--timestamp', help='Add in a specific timestamp, format YYYY-MM-DD')
    parser.add_argument('-k', '--keyword', help='Provide one keyword only')

    args = parser.parse_args()
    alf = AnalyseFile(args.file, args.log, args.timestamp, args.keyword)
    records, malformed = alf.analyse_log_file()
    create_file_summary(records, malformed)


if __name__ == "__main__":
    main()