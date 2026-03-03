import logging
from collections import Counter
from text_processor.utils import log_execution_time

@log_execution_time
def process_file(input_path, output_path):
    try:
        logging.info(f"Reading file: {input_path}")

        # Try UTF-8 first, fallback to UTF-16
        try:
            with open(input_path, "r", encoding="utf-8") as file:
                text = file.read()
        except UnicodeDecodeError:
            logging.info("UTF-8 failed, trying UTF-16 encoding")
            with open(input_path, "r", encoding="utf-16") as file:
                text = file.read()

        words = text.lower().split()
        word_counts = Counter(words)

        logging.info("Writing processed data to output file")
        with open(output_path, "w", encoding="utf-8") as file:
            for word, count in word_counts.items():
                file.write(f"{word}: {count}\n")

        logging.info("Processing completed successfully")

    except FileNotFoundError:
        logging.error("Input file not found.")
        print("Error: Input file not found.")

    except PermissionError:
        logging.error("Permission denied.")
        print("Error: Permission denied.")

    except Exception as e:
        logging.error(f"Unexpected error: {e}")
        print(f"Unexpected error: {e}")