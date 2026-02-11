import sqlite3
import pandas as pd

# 1. Corrected data with quotes around all values
holidays_2026 = [
    ('January', '2026-01-03', 'Duruthu Full Moon Poya Day'),
    ('January', '2026-01-15', 'Tamil Thai Pongal Day'),
    ('February', '2026-02-01', 'Navam Full Moon Poya Day'),
    ('February', '2026-02-04', 'Independence Day'),
    ('February', '2026-02-15', 'Mahasivarathri Day'),
    ('March', '2026-03-02', 'Madin Full Moon Poya Day'),
    ('March', '2026-03-21', 'Id-Ul-Fitr (Ramazan Festival Day)'),
    ('April', '2026-04-01', 'Bak Full Moon Poya Day'),
    ('April', '2026-04-03', 'Good Friday'),
    ('April', '2026-04-13', 'Day prior to Sinhala & Tamil New Year'),
    ('April', '2026-04-14', 'Sinhala & Tamil New Year Day'),
    ('May', '2026-05-01', 'Vesak Full Moon Poya Day / May Day'),
    ('May', '2026-05-02', 'Day following Vesak Full Moon Poya Day'),
    ('May', '2026-05-28', 'Id-Ul-Alha (Hadji Festival Day)'),
    ('May', '2026-05-30', 'Adhi Poson Full Moon Poya Day'),
    ('June', '2026-06-29', 'Poson Full Moon Poya Day'),
    ('July', '2026-07-29', 'Esala Full Moon Poya Day'),
    ('August', '2026-08-26', 'Milad-Un-Nabi (Holy Prophet\'s Birthday)'),
    ('August', '2026-08-27', 'Nikini Full Moon Poya Day'),
    ('September', '2026-09-26', 'Binara Full Moon Poya Day'),
    ('October', '2026-10-25', 'Vap Full Moon Poya Day'),
    ('November', '2026-11-08', 'Deepavali Festival Day'),
    ('November', '2026-11-24', 'Il Full Moon Poya Day'),
    ('December', '2026-12-23', 'Unduvap Full Moon Poya Day'),
    ('December', '2026-12-25', 'Christmas Day')
]

def run_project():
    conn = sqlite3.connect('SL_Holidays.db')
    cursor = conn.cursor()

    cursor.execute('DROP TABLE IF EXISTS holidays') 
    cursor.execute('''
        CREATE TABLE holidays (
            month TEXT,
            date TEXT,
            holiday_name TEXT
        )
    ''')

    cursor.executemany('INSERT INTO holidays VALUES (?,?,?)', holidays_2026)
    conn.commit()
    print("✓ Step 1: Database 'SL_Holidays.db' corrected.")

    df = pd.read_sql_query("SELECT * FROM holidays", conn)
    df.to_excel('SriLanka_Holidays_2026.xlsx', index=False)
    print("✓ Step 2: Excel sheet 'SriLanka_Holidays_2026.xlsx' corrected.")

    conn.close()

if __name__ == "__main__":
    run_project()