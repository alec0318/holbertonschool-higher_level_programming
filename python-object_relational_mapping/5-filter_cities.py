#!/usr/bin/python3
"""takes a name of a state and prints all cities in that state"""


import sys
import MySQLdb


def main():
    db = MySQLdb.connect(
        host="localhost",
        port=3306,
        user=sys.argv[1],
        passwd=sys.argv[2],
        db=sys.argv[3]
    )

    try:
        cur = db.cursor()
        try:
            query = (
                "SELECT cities.name "
                "FROM cities JOIN states "
                "ON cities.state_id = states.id "
                "WHERE states.name = %s "
                "ORDER BY cities.id ASC "
                )

            cur.execute(query, (sys.argv[4],))
            print(", ".join(row[0] for row in cur.fetchall()))

        finally:
            cur.close()
    finally:
        db.close()


if __name__ == "__main__":
    main()
