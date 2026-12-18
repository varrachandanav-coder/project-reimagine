import sqlite3

def create_connection(db_file):
    """Create a database connection to the SQLite database specified by db_file."""
    conn = None
    try:
        conn = sqlite3.connect(db_file)
    except sqlite3.Error as e:
        print(e)
    return conn

def create_tables(conn):
    """Create tables in the SQLite database."""
    try:
        cursor = conn.cursor()
        
        # Create a table for storing user inputs
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_inputs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                room_photo TEXT NOT NULL,
                budget_range TEXT NOT NULL,
                design_theme TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Create a table for storing redesign plans
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS redesign_plans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_input_id INTEGER,
                redesign_concept TEXT NOT NULL,
                suggested_changes TEXT NOT NULL,
                estimated_budget REAL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_input_id) REFERENCES user_inputs (id)
            )
        ''')
        
        conn.commit()
    except sqlite3.Error as e:
        print(e)

def main():
    database = "project_reimagine.db"
    
    # Create a database connection
    conn = create_connection(database)
    
    # Create tables
    if conn is not None:
        create_tables(conn)
        conn.close()
    else:
        print("Error! cannot create the database connection.")

if __name__ == '__main__':
    main()