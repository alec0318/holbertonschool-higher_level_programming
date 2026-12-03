#!/usr/bin/python3
"""List all cities in the database hbtn_05_4_usa"""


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
                "SELECT cities.id, cities.name, states.name "
                "FROM cities JOIN states "
                "ON cities.state_id = states.id "
                "ORDER BY cities.id ASC"
                )

            cur.execute(query)
            for row in cur.fetchall():
                print(row)

        finally:
            cur.close()
    finally:
        db.close()


if __name__ == "__main__":
    main()
