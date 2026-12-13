import argparse
import re


class AnalyseFile:
    def __init__(self, file_path, log, timestamp):
        self._file_path = file_path
        self._log = log
        self._timestamp = timestamp
    

    def analyse_log_file(self):
        with open(self._file_path, 'r') as file:
            for line in file:
                flag_match = not self._log or re.search(rf'\s{self._log}\s', line, re.I)
                timestamp_match = not self._timestamp or line.startswith(self._timestamp)
                if flag_match and timestamp_match:
                    print(line.strip())


def main():
    parser = argparse.ArgumentParser(description='CLI')
    parser.add_argument('-f', '--file', help='Filename')
    parser.add_argument('-l', '--log', help='Add in a specific log i.e WARNING, ERROR, INFO')
    parser.add_argument('-t', '--timestamp', help='Add in a specific timestamp, format YYYY-MM-DD')

    args = parser.parse_args()
    alf = AnalyseFile(args.file, args.log, args.timestamp)
    alf.analyse_log_file()


if __name__ == "__main__":
    main()