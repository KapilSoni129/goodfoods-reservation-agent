from db import load_restaurants, get_availability, make_reservation, reduce_availability, get_restaurants
import random

def recommend_branch(party_size, cuisine=None, location=None, date=None, time=None):
    restaurants = get_restaurants()
    # filter by seating_capacity
    candidates = [r for r in restaurants if r['seating_capacity'] >= party_size]
    if cuisine:
        candidates = [r for r in candidates if r['cuisine'].lower() == cuisine.lower()]
    if location:
        candidates = [r for r in candidates if location.lower() in r['location'].lower()]
    # check availability
    if date and time:
        candidates = [r for r in candidates if get_availability(r['id'], date, time) >= party_size]
    # sort by rating
    candidates.sort(key=lambda r: r['rating'], reverse=True)
    # return top 2-3
    return candidates[:3]

def check_availability(restaurant_id, date, time, party_size):
    avail = get_availability(restaurant_id, date, time)
    return avail >= party_size

def make_reservation_tool(restaurant_id=None, date=None, time=None, party_size=None, customer_name=None, contact=None, special_requests=None):
    # Validate required parameters
    missing = []
    if restaurant_id is None:
        missing.append("restaurant_id (restaurant name or ID)")
    if date is None:
        missing.append("date")
    if time is None:
        missing.append("time")
    if party_size is None:
        missing.append("party_size (number of people)")
    if customer_name is None:
        missing.append("customer_name")
    if contact is None:
        missing.append("contact (phone number or email)")
    
    if missing:
        return {"error": f"Missing required information: {', '.join(missing)}. Please ask the user for these details."}
    
    success = make_reservation(restaurant_id, date, time, party_size, customer_name, contact, special_requests)
    if success:
        return {"reservation_id": success, "restaurant_id": restaurant_id, "date": date, "time": time, "party_size": party_size}
    else:
        return {"error": "Unable to reserve. Not enough capacity or slot unavailable."}
