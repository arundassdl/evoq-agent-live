from agent.job import agent_database, JobModel

# Connect to database
agent_database.connect()

# Try to add the column if it doesn't exist
try:
    agent_database.execute_sql(
        "ALTER TABLE jobmodel ADD COLUMN job_type VARCHAR(255) DEFAULT 'bench' NOT NULL"
    )
    print("Added job_type column successfully")
except Exception as e:
    print(f"Column might already exist or error: {e}")

agent_database.close()
