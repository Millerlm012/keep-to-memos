from cli import parse_args
from takeout import parse_takeout
from memos import import_google_keep_notes


def main():
    args = parse_args()

    takeout_data = parse_takeout(args.keep)
    print("Parsed takeout zip")

    notes_imported = import_google_keep_notes(args.db_path, args.memo_id, takeout_data)
    print(f"Imported {notes_imported} notes!")


if __name__ == "__main__":
    main()
