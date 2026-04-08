import sqlite3

conn = sqlite3.connect('db.sqlite3')
cursor = conn.cursor()

try:
    cursor.execute('ALTER TABLE events_event ADD COLUMN event_type VARCHAR(20) DEFAULT "other"')
    conn.commit()
    print('event_type column added successfully')
except Exception as e:
    print(f'Error adding event_type to events_event: {e}')

try:
    cursor.execute('ALTER TABLE events_gallery ADD COLUMN event_type_id INTEGER REFERENCES events_event(id)')
    conn.commit()
    print('event_type_id column added to events_gallery')
except Exception as e:
    print(f'Error adding event_type_id to events_gallery: {e}')

# Also need to remove the old event_id column if it exists
try:
    cursor.execute('ALTER TABLE events_gallery DROP COLUMN event_id')
    conn.commit()
    print('old event_id column removed from events_gallery')
except Exception as e:
    print(f'Error removing event_id from events_gallery: {e}')

# And from custom event
try:
    cursor.execute('ALTER TABLE events_customevent DROP COLUMN event_id')
    conn.commit()
    print('old event_id column removed from events_customevent')
except Exception as e:
    print(f'Error removing event_id from events_customevent: {e}')

conn.close()