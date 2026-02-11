import sqlite3

def search_by_month():
    # Connect to the database
    conn = sqlite3.connect('SL_Holidays.db')
    cursor = conn.cursor()

    while True:
        # Get user input
        print("\n--- Holiday Search Tool ---")
        user_input = input("Enter a month (or 'q' to quit): ").strip()

        if user_input.lower() == 'q':
            print("Exiting...")
            break

        # Search query (Title Case matches "January", "February", etc.)
        month_to_search = user_input.capitalize()
        
        cursor.execute("SELECT date, holiday_name FROM holidays WHERE month = ?", (month_to_search,))
        results = cursor.fetchall()

        # Display results
        if results:
            print(f"\nFound {len(results)} holidays in {month_to_search}:")
            for row in results:
                print(f" - {row[0]}: {row[1]}")
        else:
            print(f"No holidays found for '{month_to_search}'. Try checking the spelling.")

    conn.close()

if __name__ == "__main__":
    search_by_month()