import argparse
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
        with open(self._file_path, 'r', encoding='utf8') as file:
            for line in file:
                match = self.LINE_RE.match(line)
                if not match:
                    continue

                timestamp = match.group('timestamp')
                level = match.group('level')
                message = match.group('message')

                if self._log and level != self._log.upper():
                    continue
                if self._timestamp and not timestamp.startswith(self._timestamp):
                    continue
                if self._keyword and not re.search(rf'\b{re.escape(self._keyword)}\b', message, re.I):
                    continue

                print(line.strip())
        return self

    def create_file_summary(self, _alf):
        for line in _alf:
            print(line)

def main():
    parser = argparse.ArgumentParser(description='CLI')
    parser.add_argument('-f', '--file', help='Filename')
    parser.add_argument('-l', '--log', help='Add in a specific log i.e WARNING, ERROR, INFO')
    parser.add_argument('-t', '--timestamp', help='Add in a specific timestamp, format YYYY-MM-DD')
    parser.add_argument('-k', '--keyword', help='Provide one keyword only')

    args = parser.parse_args()
    alf = AnalyseFile(args.file, args.log, args.timestamp, args.keyword)
    a = alf.analyse_log_file()
    alf.create_file_summary(a)


if __name__ == "__main__":
    main()