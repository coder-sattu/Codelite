# simple_mysql_remote_test.py

import pymysql
from pymysql import Error

# ─── Change these values ────────────────────────────────────────
SERVER_IP       = "192.168.1.120"     # ← IP of the laptop where MySQL is running
DB_USER         = "hackuser"        # user you created above
DB_PASSWORD     = "password123"
DATABASE_NAME   = "Hackathon"        # or your database name
PORT            = 3306                # default MySQL port
# ─────────────────────────────────────────────────────────────────

try:
    connection = pymysql.connect(
        host=SERVER_IP,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DATABASE_NAME,
        port=PORT,
        connect_timeout=5               # fail faster if can't reach
    )

    print("╔════════════════════════════════════╗")
    print("║       SUCCESSFULLY CONNECTED!      ║")
    print("╚════════════════════════════════════╝")
    print(f"Connected to: {DATABASE_NAME} @ {SERVER_IP}:{PORT}")
    
    # Quick test query
    with connection.cursor() as cursor:
        cursor.execute("SELECT VERSION()")
        version = cursor.fetchone()
        print(f"MySQL version: {version[0]}")
        
        cursor.execute("SHOW TABLES;")
        tables = cursor.fetchall()
        if tables:
            print("\nTables in database:")
            for table in tables:
                print(f"  - {table[0]}")
        else:
            print("No tables found (empty database)")

except Error as e:
    print("╔════════════════════════════════════════════╗")
    print("║             CONNECTION FAILED              ║")
    print("╚════════════════════════════════════════════╝")
    print(f"Error code: {e.args[0]}")
    print(f"Message:    {e.args[1]}")
    print("\nCommon fixes:")
    print("• MySQL server is running?")
    print("• Port 3306 open in firewall?")
    print("• bind-address = 0.0.0.0 or your IP in my.ini?")
    print("• User has permission from '%' or your IP?")
    print("• Correct IP / username / password?")
    print("• Both laptops on same Wi-Fi?")

finally:
    if 'connection' in locals() and connection.open:
        connection.close()
        print("\nConnection closed.")