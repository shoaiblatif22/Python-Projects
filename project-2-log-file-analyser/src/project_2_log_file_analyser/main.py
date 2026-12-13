import argparse


class AnalyseLogFile:
    parser = argparse.ArgumentParser(description='CLI')
    parser.add_argument('-f', '--file', help='Filename')

    args = parser.parse_args()

AnalyseLogFile()