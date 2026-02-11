import requests
from bs4 import BeautifulSoup
import sqlite3

def get_and_save_holidays():
    # We'll use a reliable source for 2026 holidays
    url = "https://www.officeholidays.com/countries/sri-lanka/2026"
    
    print(f"Connecting to {url}...")
    
    # Send a request to the website
    response = requests.get(url)
    
    # Parse the HTML content
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # OfficeHolidays usually uses a table with class 'country-table'
    holiday_rows = soup.find_all('tr', class_='holiday')
    
    scraped_data = []

    for row in holiday_rows:
        # Extract columns: Month/Date is usually in one, Name in another
        cells = row.find_all('td')
        if len(cells) >= 3:
            raw_date = cells[1].text.strip() # E.g., "Jan 03"
            h_name = cells[2].text.strip()   # E.g., "Duruthu Full Moon Poya"
            
            # Split the month from the date (e.g., "Jan" from "Jan 03")
            month_name = raw_date.split(' ')[0]
            
            scraped_data.append((month_name, raw_date, h_name))

    # Save to your existing database
    conn = sqlite3.connect('SL_Holidays.db')
    cursor = conn.cursor()
    
    # Clear old data to avoid duplicates
    cursor.execute('DELETE FROM holidays')
    
    # Insert new scraped data
    cursor.executemany('INSERT INTO holidays (month, date, holiday_name) VALUES (?, ?, ?)', scraped_data)
    
    conn.commit()
    conn.close()
    
    print(f"Successfully scraped and saved {len(scraped_data)} holidays to the database!")

if __name__ == "__main__":
    get_and_save_holidays()