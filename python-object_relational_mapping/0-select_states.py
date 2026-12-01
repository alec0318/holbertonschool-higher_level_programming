#!/usr/bin/env python3
"""Lists all the states"""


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
            cur.execute("SELECT * FROM states ORDER BY id ASC")
            for state in cur.fetchall():
                print(tuple(state))
        finally:
            cur.close()
    finally:
        db.close()


if __name__ == "__main__":
    main()
