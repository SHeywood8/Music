from mdb_classes import MusicDatabase
import pickle_interactions as pkl

def update_table():
    cd_mdb:MusicDatabase = pkl.load_mdb("data/cd.pkl")
    if cd_mdb == None:
        return

    with open('data/album_table.md', 'w') as f:
        f.write(cd_mdb.to_md_table())
        f.close()
    print("Table successfully updated.")
    return