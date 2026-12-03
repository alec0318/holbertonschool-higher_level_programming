#!/usr/bin/python3
"""Takes the arguments and display the values,
but it is safe from SQL injections"""


import sys
import MySQLdb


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
            query = (
                "SELECT * FROM states "
                "WHERE BINARY name = %s "
                "ORDER BY id ASC"
            )

            cur.execute(query, (sys.argv[4],))
            for state in cur.fetchall():
                print(state)

        finally:
            cur.close()
    finally:
        db.close()


if __name__ == "__main__":
    main()
