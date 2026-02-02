import asyncio
import asyncpg
import os

# Using the URL provided earlier
DB_URL = "postgresql://postgres:rf2EMELymB.9AD.@db.buybshurzvdpnzjpofpb.supabase.co:5432/postgres"

async def main():
    print(f"Connecting to database...")
    try:
        conn = await asyncpg.connect(DB_URL)
    except Exception as e:
        print(f"Connection failed: {e}")
        return

    try:
        # Check if user exists
        row = await conn.fetchrow("SELECT * FROM stations WHERE id = 'STN-1234'")
        if row:
            print("User STN-1234 exists. Updating password...")
            await conn.execute("UPDATE stations SET password = 'password' WHERE id = 'STN-1234'")
        else:
            print("Creating user STN-1234...")
            await conn.execute("""
                INSERT INTO stations (id, name, password, role, "updatedAt")
                VALUES ('STN-1234', 'Local Tester', 'password', 'engineer', NOW())
            """)
        print("SUCCESS! Credentials created.")
    except Exception as e:
        print(f"Error executing query: {e}")
    finally:
        await conn.close()

if __name__ == "__main__":
    asyncio.run(main())
