#!/usr/bin/python3
"""Lists all states that start with N"""


import MySQLdb
import sys


def main():
    db = MySQLdb.connect(
        host="localhost",
        port=3306,
        user=sys.argv[1],
        passwd=sys.argv[2],
        db=sys.argv[3],
    )

    try:
        cur = db.cursor()
        try:
            cur.execute(
                "SELECT * FROM states WHERE BINARY name "
                "LIKE 'N%' ORDER BY id ASC"
                )
            for state in cur.fetchall():
                print(state)
        finally:
            cur.close()
    finally:
        db.close()


if __name__ == "__main__":
    main()
