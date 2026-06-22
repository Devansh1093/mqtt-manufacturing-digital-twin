import sqlite3

# Database connection
conn = sqlite3.connect("factory.db", check_same_thread=False)

cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS factory_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    machine_a TEXT,
    conveyor TEXT,
    machine_b TEXT
)
""")

conn.commit()

# Insert factory state
def insert_factory_state(state):

    cursor.execute("""
    INSERT INTO factory_logs (
        machine_a,
        conveyor,
        machine_b
    )
    VALUES (?, ?, ?)
    """, (
        state.get("Machine_A"),
        state.get("Conveyor"),
        state.get("Machine_B")
    ))

    conn.commit()

# Get recent logs
def get_recent_logs():

    cursor.execute("""
    SELECT *
    FROM factory_logs
    ORDER BY timestamp DESC
    LIMIT 10
    """)

    return cursor.fetchall()

# Failure count
def get_failure_count():

    cursor.execute("""
    SELECT COUNT(*)
    FROM factory_logs
    WHERE machine_a = 'FAILED'
    """)

    return cursor.fetchone()[0]

# Machine utilization
def get_machine_utilization():

    cursor.execute("""
    SELECT COUNT(*)
    FROM factory_logs
    """)

    total = cursor.fetchone()[0]

    cursor.execute("""
    SELECT COUNT(*)
    FROM factory_logs
    WHERE machine_a = 'ACTIVE'
    """)

    active = cursor.fetchone()[0]

    if total == 0:
        return 0

    utilization = (active / total) * 100

    return round(utilization, 2)