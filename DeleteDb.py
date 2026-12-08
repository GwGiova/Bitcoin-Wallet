import sqlite3

#File used only in tests to eliminate the tables, since every key I generate is random and I dont use them.
#DONT execute this file if you have started the DB with your private keys!!!!

Connection = sqlite3.connect("keys.db")
Cursor = Connection.cursor()

# Delete tables
Cursor.execute("DROP TABLE IF EXISTS PrivateKeys")
Cursor.execute("DROP TABLE IF EXISTS PublicKeys")

Connection.close()