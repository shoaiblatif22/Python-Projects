import argparse
import re



def analyse_log_file(file_path, flag):
    with open(file_path, 'r') as file:
        for line in file:
            if re.search(rf'\s{flag}\s', line, re.I):
                print(line.strip())



def main():
    parser = argparse.ArgumentParser(description='CLI')
    parser.add_argument('-f', '--file', help='Filename')
    parser.add_argument('-l', '--log', help='Add in a specific log i.e WARNING, ERROR, INFO')

    args = parser.parse_args()
    analyse_log_file(args.file, args.log)

if __name__ == "__main__":
    main()
