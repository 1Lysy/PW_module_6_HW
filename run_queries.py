import sqlite3


def run_query(cursor, number):
    with open(f"query_{number}.sql", encoding="utf-8") as f:
        sql = f.read()
    cursor.execute(sql)
    return cursor.fetchall()


if __name__ == "__main__":
    with sqlite3.connect("university.db") as con:
        cur = con.cursor()
        for n in range(1, 11):
            print(f"query_{n}:")
            for row in run_query(cur, n):
                print("  ", row)