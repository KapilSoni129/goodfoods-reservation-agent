import csv
import json
from datetime import datetime

DATA_FILE = 'data/restaurants.csv'
# reservations stored in-memory for simplicity
reservations = []
# availability dict: { (restaurant_id, date_str, time_str): seats_available }
availability = {}

def load_restaurants():
    restaurants = []
    with open(DATA_FILE, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            row['id'] = int(row['id'])
            row['seating_capacity'] = int(row['seating_capacity'])
            row['rating'] = float(row['rating'])
            restaurants.append(row)
    return restaurants

def initialize_availability(restaurants, start_date, num_days, slots):
    """
    For each restaurant, for each date in next num_days, for each slot in slots,
    set full capacity = seating_capacity.
    """
    for r in restaurants:
        for i in range(num_days):
            dt = start_date + timedelta(days=i)
            date_str = dt.strftime('%Y-%m-%d')
            for time_str in slots:
                availability[(r['id'], date_str, time_str)] = r['seating_capacity']

def get_availability(restaurant_id, date_str, time_str):
    key = (restaurant_id, date_str, time_str)
    return availability.get(key, 0)

def reduce_availability(restaurant_id, date_str, time_str, party_size):
    key = (restaurant_id, date_str, time_str)
    if availability.get(key, 0) >= party_size:
        availability[key] -= party_size
        return True
    return False

def make_reservation(restaurant_id, date_str, time_str, party_size, customer_name, contact, special_requests=None):
    if reduce_availability(restaurant_id, date_str, time_str, party_size):
        reservation_id = len(reservations) + 1
        reservations.append({
            "reservation_id": reservation_id,
            "restaurant_id": restaurant_id,
            "date": date_str,
            "time": time_str,
            "party_size": party_size,
            "customer_name": customer_name,
            "contact": contact,
            "special_requests": special_requests
        })
        return reservation_id
    else:
        return None

def get_restaurants():
    return load_restaurants()
