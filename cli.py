import argparse


def parse_args():
    parser = argparse.ArgumentParser(
        prog="Google Keep to Memos",
        description="Reads Google Takeout Keep zip and converts notes to Memos.",
    )
    parser.add_argument("--keep", required=True, help="The path to the Takeout zip.")
    parser.add_argument(
        "--memo-id", required=True, help="The ID to correlate notes to in Memos."
    )
    parser.add_argument("--db-path", required=True, help="The path to the sqlite db.")

    return parser.parse_args()
