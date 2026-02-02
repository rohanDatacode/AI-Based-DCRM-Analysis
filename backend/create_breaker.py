import asyncio
import asyncpg
import os

# Using the configured URL
DB_URL = "postgresql://postgres:rf2EMELymB.9AD.@db.buybshurzvdpnzjpofpb.supabase.co:5432/postgres"

async def main():
    print(f"Connecting to database to seed breaker...")
    try:
        conn = await asyncpg.connect(DB_URL)
    except Exception as e:
        print(f"Connection failed: {e}")
        return

    try:
        # Check if station exists (we created STN-1234 earlier)
        station_id = 'STN-1234'
        res = await conn.fetchrow("SELECT id FROM stations WHERE id = $1", station_id)
        
        if not res:
            print(f"Station {station_id} not found! Run the user creation script first.")
            return

        breaker_name = "Breaker-400kV-A"
        
        # Check if breaker exists
        existing_breaker = await conn.fetchrow("SELECT id FROM breakers WHERE name = $1 AND \"stationId\" = $2", breaker_name, station_id)
        
        if existing_breaker:
            print(f"Breaker '{breaker_name}' already exists.")
        else:
            print(f"Creating breaker '{breaker_name}'...")
            # Insert sample breaker linked to the station
            await conn.execute("""
                INSERT INTO breakers (id, name, type, manufacturer, voltage, status, "stationId", "updatedAt")
                VALUES (gen_random_uuid(), $1, 'SF6', 'Siemens', 400, 'ACTIVE', $2, NOW())
            """, breaker_name, station_id)
            print("SUCCESS! Sample breaker created.")

    except Exception as e:
        print(f"Error executing query: {e}")
    finally:
        await conn.close()

if __name__ == "__main__":
    asyncio.run(main())
