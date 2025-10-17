from collectionmanager import CollectionManager
from backupmanager import BackupManager
import restinterface

# TODO Add docstrings to each function

def print_info(lines):
    """Prints each line in the provided list of strings."""
    for line in lines:
        print(line)

def test_overview(cm):
    """Tests the overview() funtionality of CollectionManager"""
    print("---------- Overview")
    for e in cm.overview():
        print(e)

def test_list(cm):
    """Tests the detailed_overview() functionality of CollectionManager"""
    print("---------- List")
    for e in cm.detailed_overview():
        print_info(e)
        print("---")
    
def test_info(cm):
    """Tests the info() functionality of CollectionManager"""
    print("---------- Info")
    print_info(cm.info("collection 1"))

def test_search(cm):
    """Tests the search() functionality of CollectionManager"""
    print("---------- Search for 'collection'")
    for e in cm.search("collection"):
        print(e)

    print("---------- Search for '1'")
    for e in cm.search("1"):
        print(e)

def test_unbackup(cm, bm):

    print("---------- Unbackup")
    print("-- before")
    print_info(cm.info("collection 2"))

    print("-- removing something that does not exist")
    bm.unbackup(cm.get("collection 2"), "disk", "May 2025");
    print_info(cm.info("collection 2"))

    print("-- removing something that exists")
    bm.unbackup(cm.get("collection 2"), "disk", "April 2025");
    print_info(cm.info("collection 2"))

def test_edit(cm):
    print("---------- Edit")
    print("-- full edit")
    cm.edit("collection 1", "yesterday", False)
    print_info(cm.info("collection 1"))
    print("-- partial edit")
    cm.edit("collection 1", "today")
    print_info(cm.info("collection 1"))

def test_delete(cm):
    print("---------- Delete")
    cm.delete("collection 3")
    for e in cm.overview():
        print(e)

def test_json(cm, bm):
    print("---------- JSON tests")
    print("---------- JSON Overview")
    print(cm.overview_json())

    print("---------- JSON Detailed Overview")
    print(cm.detailed_overview_json())

    print("---------- JSON Info")
    print (cm.info_json("collection 1"))

    print("---------- JSON Search")
    print (cm.search_json("collection 1"))
    

def test_collmanager(cm, bm):
    
    cm.add_collection("collection 1", "first collection", "2024", "2025", True)
    cm.add_collection("collection 2", "second collection", "2024", "2025", True)
    cm.add_collection("collection 3", "third collection", "2024", "2025", True)
    
    bm.add_backup(cm.get("collection 1"), "disk", "April 2025", "on my desk")
    bm.add_backup(cm.get("collection 1"), "disk", "May 2025", "on my desk")
    bm.add_backup(cm.get("collection 2"), "disk", "March 2025", "on my desk")
    bm.add_backup(cm.get("collection 2"), "disk", "April 2025", "on my desk")

    test_overview(cm)
    test_list(cm)
    test_info(cm)
    test_search(cm)
    test_unbackup(cm, bm)
    test_edit(cm)
    test_delete(cm)
    #test_json(cm, bm)


def main():
    cm = CollectionManager()
    bm = BackupManager()
    test_collmanager(cm, bm)

if __name__ == "__main__":
    main()

