import pandas as pd
import numpy as np
import random

np.random.seed(42)
random.seed(42)

cities = ["Mumbai", "Delhi", "Bangalore", "Hyderabad", "Chennai", "Pune", "Kolkata", "Ahmedabad", "Jaipur", "Surat"]
cuisines = ["North Indian", "South Indian", "Chinese", "Italian", "Fast Food", "Biryani", "Pizza", "Mughlai", "Thai", "Continental", "Bakery", "Cafe"]
areas = {
    "Mumbai": ["Bandra", "Andheri", "Juhu", "Colaba", "Powai", "Worli"],
    "Delhi": ["Connaught Place", "Hauz Khas", "Lajpat Nagar", "Karol Bagh", "Saket", "Vasant Kunj"],
    "Bangalore": ["Koramangala", "Indiranagar", "Whitefield", "HSR Layout", "JP Nagar", "Jayanagar"],
    "Hyderabad": ["Banjara Hills", "Jubilee Hills", "Hitech City", "Gachibowli", "Madhapur", "Ameerpet"],
    "Chennai": ["Anna Nagar", "T Nagar", "Velachery", "Adyar", "Nungambakkam", "Egmore"],
    "Pune": ["Koregaon Park", "Baner", "Aundh", "Kothrud", "Viman Nagar", "Hinjewadi"],
    "Kolkata": ["Park Street", "Salt Lake", "New Town", "Ballygunge", "Alipore", "Behala"],
    "Ahmedabad": ["Satellite", "Prahlad Nagar", "Navrangpura", "Vastrapur", "Bodakdev", "CG Road"],
    "Jaipur": ["MI Road", "C-Scheme", "Vaishali Nagar", "Malviya Nagar", "Mansarovar", "Jagatpura"],
    "Surat": ["Adajan", "Vesu", "Pal", "Athwa", "Citylight", "Udhna"],
}

restaurant_types = ["Casual Dining", "Quick Bites", "Cafe", "Fine Dining", "Food Truck", "Bakery", "Bar", "Delivery Only"]
names_prefix = ["The", "Royal", "Spice", "Green", "Golden", "Urban", "City", "Fresh", "Star", "Classic", "Desi", "Masala"]
names_suffix = ["Kitchen", "Bites", "Diner", "Cafe", "Grill", "House", "Corner", "Express", "Hub", "Garden", "Palace", "Point"]

n = 1200
rows = []
for _ in range(n):
    city = random.choice(cities)
    cuisine = random.choice(cuisines)
    rest_type = random.choice(restaurant_types)
    cost = random.choice([150, 200, 300, 400, 500, 600, 700, 800, 1000, 1200, 1500])
    rating = round(np.clip(np.random.normal(3.7, 0.6), 1.5, 5.0), 1)
    votes = int(np.random.exponential(300) + 20)
    has_online = random.choice([True, True, False])
    has_table = random.choice([True, False, False])
    name = f"{random.choice(names_prefix)} {random.choice(names_suffix)}"
    area = random.choice(areas[city])
    rows.append({
        "name": name,
        "city": city,
        "area": area,
        "cuisine": cuisine,
        "restaurant_type": rest_type,
        "avg_cost_for_two": cost,
        "rating": rating,
        "votes": votes,
        "online_order": has_online,
        "book_table": has_table,
    })

df = pd.DataFrame(rows)
df.to_csv("zomato_data.csv", index=False)
print(f"Generated {len(df)} rows")
print(df.head())
