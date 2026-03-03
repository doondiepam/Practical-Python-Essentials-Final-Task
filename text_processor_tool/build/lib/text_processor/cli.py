import argparse
from text_processor.processor import process_file
from text_processor.logger import setup_logger

def main():
    setup_logger()

    parser = argparse.ArgumentParser(description="Text File Processing Tool")
    parser.add_argument("input", help="Path to input text file")
    parser.add_argument("output", help="Path to output text file")

    args = parser.parse_args()

    process_file(args.input, args.output)

if __name__ == "__main__":
    main()