import sqlite3

#The file is currently a sketch since I have to adjust the columns values etc..
#But it will hold the main instruction to create the tables
#The file to insert the key values in the DB will be created soon..

Connection = sqlite3.connect("keys.db")

Cursor = Connection.cursor()

#Table to memorize the Private Keys Values
Cursor.execute("CREATE TABLE PrivateKeys(IntegerValue TEXT(78, 0), HexValue TEXT(32), BinaryValue TEXT(32), WIF TEXT(52))")

#Table to memorize the Public Keys Values
Cursor.execute("CREATE TABLE PublicKeys(IntegerValue TEXT(78, 0), HexValue TEXT(32), BinaryValue TEXT(32))")

Connection.close()