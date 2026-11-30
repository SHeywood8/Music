from mdb_classes import MusicDatabase
import pickle_interactions as pkl

def update_readme():
    cd_mdb:MusicDatabase = pkl.load_mdb("data/cd.pkl")
    if cd_mdb == None:
        return

    vinyl_mdb:MusicDatabase = pkl.load_mdb("data/vinyl.pkl")

    html = """<h1>Music</h1>

<h3>Links</h3>

<a href="https://www.last.fm/user/Jam847">last.fm</a>

<a href="https://openscrobbler.com/">OpenScrobbler</a>

<a href="https://www.discogs.com/user/jam847/collection">Discogs (🖸)</a>

<h3>CDs</h3>

"""
    html += cd_mdb.to_html()
    html += """

<h3>Vinyls</h3>

"""
    html+= vinyl_mdb.to_html()

    with open('README.md', 'w') as f:
        f.write(html)
        f.close()
    print("README.md successfully updated.")
    return

if __name__ == "__main__":
    update_readme()