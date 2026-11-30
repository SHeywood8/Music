import sys,os
import pickle_interactions as pkl
import info_inputs as inp

from new_mdb import new_mdb

from add_entry import add_entry
from delete_entry import delete_entry
from print_mdb import print_mdb
from query_mdb import query_mdb
from update_readme import update_readme
from update_table import update_table

from mdb_classes import MusicDatabase

def main(filepath):
    while True:
        content = input("What would you like to do?\n")
        match content.lower():
            case "help" | "?":
                print("""===Command List===
ad, add - Add an entry to the Database.
rm, remove - Remove an entry from the Database.
pr, print - Print the full Database. Use `query` for more precision.
qr, query - Find and edit an album entry.
up, update - Update project README.md.
ta, table - Generate album table.
end, '' - Exit this program.
Help, ? - Show this list.
===Command List===""")
            case "ad" | "add":
                add_entry(filepath)
            case "rm" | "remove":
                delete_entry(filepath)
            case "pr" | "print":
                print_mdb(filepath)
            case "qr" | "query":
                query_mdb(filepath)
            case "up" | "update":
                update_readme()
            case "ta" | "table":
                update_table()
            case "end" | '':
                return
            case _:
                print(f"Command {content} not found. Type 'Help' or '?' for list of commands.")

def get_mdb_filepath():
    response = input("Which Database would you like to edit?\n1. CD\n2. Vinyl\n")
    match response.lower():
        case "1" | "cd":
            filepath = os.path.abspath("data/cd.pkl")
        case "2" | "vinyl":
            filepath = os.path.abspath("data/vinyl.pkl")
        case _:
            print("Invalid input.")
            get_mdb_filepath()

    if not os.path.exists(filepath):
        conf = input(f"Database not found at location {filepath}.\n Create new Database? [Y/n]: ")
        if conf.lower() == "y":
            new_mdb(filepath)
        else:
            get_mdb_filepath()
    return filepath


if __name__ == "__main__":
    # # old code
    # args = sys.argv
    # try:
    #     filepath = args[1]
    # except:
    #     filepath = ''
    #     print("File path not found or not included. Using default file path.")

    main(get_mdb_filepath())