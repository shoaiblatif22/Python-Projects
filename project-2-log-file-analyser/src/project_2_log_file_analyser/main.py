import argparse
import re



def analyse_log_file(file_path):
    with open(file_path, 'r') as file:
        for line in file:
            if re.search(r'\sERROR\s', line, re.M|re.I):
                print(line.strip())



def main():
    parser = argparse.ArgumentParser(description='CLI')
    parser.add_argument('-f', '--file', help='Filename')

    args = parser.parse_args()
    analyse_log_file(args.file)

if __name__ == "__main__":
    main()
