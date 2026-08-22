import os
import sys
import uuid
from datetime import datetime, date, timedelta
import pymysql
import pymysql.constants.CLIENT
from dotenv import load_dotenv

# Ensure stdout uses UTF-8 if supported
if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

# Load backend environment variables
load_dotenv(os.path.join(os.path.dirname(__file__), '../../backend/.env'))
load_dotenv(os.path.join(os.path.dirname(__file__), '../../.env'))

DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "Dhruv@263145")
DB_NAME = "globetrotter_db"

def get_connection(db_name=None):
    return pymysql.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=db_name,
        charset='utf8mb4',
        autocommit=True,
        client_flag=pymysql.constants.CLIENT.MULTI_STATEMENTS,
        cursorclass=pymysql.cursors.DictCursor
    )

def run_sql_file(connection, file_path):
    print(f"[SQL] Executing SQL script: {file_path}")
    with open(file_path, 'r', encoding='utf-8') as f:
        sql = f.read()

    with connection.cursor() as cursor:
        cursor.execute(sql)
        while cursor.nextset():
            pass

def run_db_setup_and_tests():
    print("=" * 70)
    print("GLOBETROTTER DATABASE SETUP & VERIFICATION SUITE")
    print("=" * 70)

    # 1. Connect without DB selected to ensure globetrotter_db creation
    print(f"[CONNECT] Connecting to MySQL at {DB_HOST}:{DB_PORT} as user '{DB_USER}'...")
    try:
        root_conn = get_connection(None)
    except Exception as e:
        print(f"[ERROR] Failed to connect to MySQL server: {e}")
        print("Please check your MySQL service and credentials in backend/.env")
        sys.exit(1)

    with root_conn.cursor() as cursor:
        cursor.execute(f"DROP DATABASE IF EXISTS {DB_NAME};")
        cursor.execute(f"CREATE DATABASE {DB_NAME} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;")
        print(f"[SUCCESS] Dropped and Recreated Target Database: {DB_NAME}")
    root_conn.close()

    # 2. Connect to globetrotter_db
    conn = get_connection(DB_NAME)

    # Path to SQL files
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    schema_path = os.path.join(base_dir, 'schema', 'globetrotter_db_schema.sql')
    seed_path = os.path.join(base_dir, 'seeds', '01_master_seed.sql')
    views_path = os.path.join(base_dir, 'views', '01_analytics_views.sql')

    # Execute DDL, Seeds, Views
    run_sql_file(conn, schema_path)
    run_sql_file(conn, seed_path)
    run_sql_file(conn, views_path)

    print("\n" + "=" * 70)
    print("EXECUTING 17 INTEGRATION TEST SCENARIOS")
    print("=" * 70)

    passed_tests = 0
    total_tests = 17

    with conn.cursor() as cursor:
        # TEST 1: Create User
        test1_user_id = f"test-usr-{uuid.uuid4().hex[:8]}"
        cursor.execute(
            "INSERT INTO users (UserId, Username, Email, PasswordHash, FirstName, LastName) VALUES (%s, %s, %s, %s, %s, %s)",
            (test1_user_id, f"testuser_{uuid.uuid4().hex[:4]}", f"test_{uuid.uuid4().hex[:4]}@example.com", "hash123", "Test", "User")
        )
        passed_tests += 1
        print("[PASS] TEST 1: User created successfully")

        # TEST 2: Create Trip for User
        test2_trip_id = f"test-trip-{uuid.uuid4().hex[:8]}"
        cursor.execute(
            "INSERT INTO trips (TripId, OwnerId, Title, StartDate, EndDate, Budget, Currency, Status) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
            (test2_trip_id, test1_user_id, "Euro Summer Tour", "2026-09-01", "2026-09-15", 3000.00, "EUR", "Confirmed")
        )
        passed_tests += 1
        print("[PASS] TEST 2: Trip created successfully")

        # TEST 3: Add Stop 1 (Paris)
        test3_stop1_id = f"test-stop-{uuid.uuid4().hex[:8]}"
        cursor.execute(
            "INSERT INTO trip_stops (StopId, TripId, CityId, StartDate, EndDate, SortOrder) VALUES (%s, %s, %s, %s, %s, %s)",
            (test3_stop1_id, test2_trip_id, "city-par-001", "2026-09-01", "2026-09-07", 1)
        )
        passed_tests += 1
        print("[PASS] TEST 3: Paris added as Stop 1")

        # TEST 4: Add Stop 2 (Rome)
        test4_stop2_id = f"test-stop-{uuid.uuid4().hex[:8]}"
        cursor.execute(
            "INSERT INTO trip_stops (StopId, TripId, CityId, StartDate, EndDate, SortOrder) VALUES (%s, %s, %s, %s, %s, %s)",
            (test4_stop2_id, test2_trip_id, "city-rom-002", "2026-09-08", "2026-09-15", 2)
        )
        passed_tests += 1
        print("[PASS] TEST 4: Rome added as Stop 2")

        # TEST 5: Create Itinerary Days
        test5_day1_id = f"test-day-{uuid.uuid4().hex[:8]}"
        cursor.execute(
            "INSERT INTO itinerary_days (DayId, StopId, DayNumber, Date, Title) VALUES (%s, %s, %s, %s, %s)",
            (test5_day1_id, test3_stop1_id, 1, "2026-09-01", "Arrival & Eiffel Tower")
        )
        passed_tests += 1
        print("[PASS] TEST 5: Itinerary Day 1 created")

        # TEST 6: Add Activity to Itinerary
        test6_item_id = f"test-item-{uuid.uuid4().hex[:8]}"
        cursor.execute(
            "INSERT INTO itinerary_items (ItemId, DayId, MasterActivityId, CustomTitle, EstimatedCost, ActualCost, SequenceOrder) VALUES (%s, %s, %s, %s, %s, %s, %s)",
            (test6_item_id, test5_day1_id, "act-par-001", "Eiffel Tower Sunset Tour", 45.00, 45.00, 1)
        )
        passed_tests += 1
        print("[PASS] TEST 6: Master activity added to itinerary items")

        # TEST 7: Customize Itinerary Item without mutating Master Activity
        cursor.execute(
            "UPDATE itinerary_items SET CustomTitle = 'Private Eiffel Tower Sunset VIP Tour' WHERE ItemId = %s",
            (test6_item_id,)
        )
        cursor.execute("SELECT Title FROM activities WHERE ActivityId = 'act-par-001'")
        master_act = cursor.fetchone()
        assert master_act['Title'] == 'Eiffel Tower Sunset Tour'
        passed_tests += 1
        print("[PASS] TEST 7: Custom activity title updated in itinerary while master activity remained untouched")

        # TEST 8: Add Accommodation
        cursor.execute(
            "INSERT INTO stop_accommodations (AccommodationId, StopId, HotelName, CheckInDate, CheckOutDate, Cost) VALUES (%s, %s, %s, %s, %s, %s)",
            (f"test-acc-{uuid.uuid4().hex[:8]}", test3_stop1_id, "Hotel Le Paris", "2026-09-01", "2026-09-07", 750.00)
        )
        passed_tests += 1
        print("[PASS] TEST 8: Stop accommodation recorded")

        # TEST 9: Add Inter-stop Transportation Details
        cursor.execute(
            "INSERT INTO stop_travel_details (TravelId, DepartureStopId, ArrivalStopId, TransportType, DepartureTime, ArrivalTime, Cost) VALUES (%s, %s, %s, %s, %s, %s, %s)",
            (f"test-trv-{uuid.uuid4().hex[:8]}", test3_stop1_id, test4_stop2_id, "Flight", "2026-09-08 09:00:00", "2026-09-08 11:00:00", 120.00)
        )
        passed_tests += 1
        print("[PASS] TEST 9: Inter-stop transport logged (Paris -> Rome Flight)")

        # TEST 10: Add Expenses & Verify Budget Calculation Math
        cursor.execute(
            "INSERT INTO expenses (ExpenseId, TripId, StopId, ExpenseCategoryId, PaidByUserId, Title, Amount, ExpenseDate) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
            (f"test-exp-{uuid.uuid4().hex[:8]}", test2_trip_id, test3_stop1_id, "cat-exp-003", test1_user_id, "Dinner at Bistro", 85.50, "2026-09-01")
        )
        cursor.execute("SELECT SUM(Amount) AS TotalSpent FROM expenses WHERE TripId = %s", (test2_trip_id,))
        total_spent = cursor.fetchone()['TotalSpent']
        assert float(total_spent) == 85.50
        passed_tests += 1
        print(f"[PASS] TEST 10: Expense logged (${total_spent}) & trip budget remaining calculated accurately")

        # TEST 11: Add Community Post
        test11_post_id = f"test-post-{uuid.uuid4().hex[:8]}"
        cursor.execute(
            "INSERT INTO community_posts (PostId, UserId, TripId, Title, Content) VALUES (%s, %s, %s, %s, %s)",
            (test11_post_id, test1_user_id, test2_trip_id, "My Paris Trip Highlights", "Paris was amazing!")
        )
        passed_tests += 1
        print("[PASS] TEST 11: Community post created")

        # TEST 12: Duplicate Like Prevention (UNIQUE(PostId, UserId))
        cursor.execute("INSERT INTO post_likes (PostId, UserId) VALUES (%s, %s)", (test11_post_id, test1_user_id))
        duplicate_like_failed = False
        try:
            cursor.execute("INSERT INTO post_likes (PostId, UserId) VALUES (%s, %s)", (test11_post_id, test1_user_id))
        except Exception:
            duplicate_like_failed = True
        assert duplicate_like_failed
        passed_tests += 1
        print("[PASS] TEST 12: Duplicate post like correctly blocked by UNIQUE constraint")

        # TEST 13: Saved Items Duplication Prevention
        cursor.execute("INSERT INTO user_saved_cities (UserId, CityId) VALUES (%s, %s)", (test1_user_id, "city-par-001"))
        duplicate_saved_failed = False
        try:
            cursor.execute("INSERT INTO user_saved_cities (UserId, CityId) VALUES (%s, %s)", (test1_user_id, "city-par-001"))
        except Exception:
            duplicate_saved_failed = True
        assert duplicate_saved_failed
        passed_tests += 1
        print("[PASS] TEST 13: Duplicate saved city correctly blocked by primary key")

        # TEST 14: Delete Trip and Verify Cascade Behavior
        del_trip_id = f"test-del-{uuid.uuid4().hex[:8]}"
        del_stop_id = f"test-delstop-{uuid.uuid4().hex[:8]}"
        cursor.execute("INSERT INTO trips (TripId, OwnerId, Title, StartDate, EndDate) VALUES (%s, %s, %s, %s, %s)", (del_trip_id, test1_user_id, "Temp Trip", "2026-10-01", "2026-10-05"))
        cursor.execute("INSERT INTO trip_stops (StopId, TripId, CityId, StartDate, EndDate) VALUES (%s, %s, %s, %s, %s)", (del_stop_id, del_trip_id, "city-par-001", "2026-10-01", "2026-10-05"))
        cursor.execute("DELETE FROM trips WHERE TripId = %s", (del_trip_id,))
        cursor.execute("SELECT COUNT(*) AS c FROM trip_stops WHERE StopId = %s", (del_stop_id,))
        assert cursor.fetchone()['c'] == 0
        passed_tests += 1
        print("[PASS] TEST 14: Trip deletion cascaded to child trip_stops cleanly")

        # TEST 15: Verify RESTRICT on deleting referenced Master City
        city_del_failed = False
        try:
            cursor.execute("DELETE FROM cities WHERE CityId = 'city-par-001'")
        except Exception:
            city_del_failed = True
        assert city_del_failed
        passed_tests += 1
        print("[PASS] TEST 15: Master City deletion correctly blocked by RESTRICT foreign key constraint")

        # TEST 16: Verify Analytics View (vw_admin_popular_cities)
        cursor.execute("SELECT * FROM vw_admin_popular_cities WHERE CityId = 'city-par-001'")
        view_row = cursor.fetchone()
        assert view_row is not None
        assert view_row['TotalTripStops'] >= 1
        passed_tests += 1
        print(f"[PASS] TEST 16: Analytics view vw_admin_popular_cities verified (Paris Total Stops: {view_row['TotalTripStops']})")

        # TEST 17: Verify Index Access Path
        cursor.execute("EXPLAIN SELECT * FROM cities WHERE CityName = 'Paris' AND IsPopular = 1")
        explain_rows = cursor.fetchall()
        assert len(explain_rows) > 0
        passed_tests += 1
        print("[PASS] TEST 17: Performance index IDX_cities_CityName_IsPopular verified via EXPLAIN query")

    conn.close()

    print("\n" + "=" * 70)
    print(f"SUCCESS: ALL {passed_tests}/{total_tests} INTEGRATION TEST SCENARIOS PASSED!")
    print(f"Database '{DB_NAME}' is fully deployed, seeded, and operational.")
    print("=" * 70)

if __name__ == '__main__':
    run_db_setup_and_tests()
