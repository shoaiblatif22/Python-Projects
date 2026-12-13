import argparse
import re


def analyse_log_file(file_path, flag, timestamp):
    with open(file_path, 'r') as file:
        for line in file:
            flag_match = not flag or re.search(rf'\s{flag}\s', line, re.I)
            timestamp_match = not timestamp or line.startswith(timestamp)
            if flag_match and timestamp_match:
                print(line.strip())


def main():
    parser = argparse.ArgumentParser(description='CLI')
    parser.add_argument('-f', '--file', help='Filename')
    parser.add_argument('-l', '--log', help='Add in a specific log i.e WARNING, ERROR, INFO')
    parser.add_argument('-t', '--timestamp', help='Add in a specific timestamp, format YYYY-MM-DD')

    args = parser.parse_args()
    analyse_log_file(args.file, args.log, args.timestamp)


if __name__ == "__main__":
    main()