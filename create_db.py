import sqlite3

def create_db():
    # This function connects to the database (or creates it if it doesn't exist)
    # and then creates the necessary tables.
    
    # Connect to the SQLite database. If the file doesn't exist, it will be created.
    con = sqlite3.connect(database=r'ims.db')
    cur = con.cursor() # The cursor allows us to execute SQL commands.

    # SQL command to create the 'employee' table.
    # 'CREATE TABLE IF NOT EXISTS' prevents an error if the table already exists.
    cur.execute("CREATE TABLE IF NOT EXISTS employee(eid INTEGER PRIMARY KEY, name text, email text, gender text, contact text, dob text, doj text, pass text, utype text, address text, salary text)")
    
    # SQL command to create the 'supplier' table.
    cur.execute("CREATE TABLE IF NOT EXISTS supplier(invoice INTEGER PRIMARY KEY, name text, contact text, desc text)")

    # SQL command to create the 'category' table.
    cur.execute("CREATE TABLE IF NOT EXISTS category(cid INTEGER PRIMARY KEY, name text)")

    # SQL command to create the 'product' table.
    cur.execute("CREATE TABLE IF NOT EXISTS product(pid INTEGER PRIMARY KEY, Category text, Supplier text, name text, price text, qty text, status text)")

    con.commit() # Save the changes to the database.
    con.close() # Close the connection to the database.
    
    print("Database and tables created successfully.")

# Run the function to create the database and tables.
create_db()