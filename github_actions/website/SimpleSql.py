import sqlite3
from abstract_database_connection import AbstractDatabaseConnection

def create_table():
    print("Creating tables...")
    con = sqlite3.connect("contracts.db") 
    cur = con.cursor()
    cur.execute(
        "DROP TABLE IF EXISTS contracts"
    )

    cur.execute(
        """
        CREATE TABLE contracts(
            contract_address VARCHAR (1000), 
            chal_no INT,
            PRIMARY KEY (contract_address)
        );
        """
    )

    con.commit()

def add_entry(address, chal_no):
    con = sqlite3.connect("contracts.db") 
    cur = con.cursor()

    cur.execute(
        """
        INSERT INTO contracts(contract_address,chal_no) VALUES(?,?)
        """, [address, chal_no]
    )

    con.commit()

def get_entry(address):
    with AbstractDatabaseConnection('contracts.db') as con:
        cur = con.cursor()
        try:
            cur.execute(
                """
                SELECT chal_no
                FROM contracts
                WHERE contract_address = ?
                """, [address]
            )
            rows = cur.fetchall()
                    
        except Exception as err:
            return 'SQLite error: %s' % str(err) 
        return rows
    
if __name__ == "__main__":
    create_table()