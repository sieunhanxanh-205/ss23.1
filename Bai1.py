import os
import math
import datetime

def create_log_dir(dir_name):
    if not os.path.exists(dir_name):
        os.makedirs(dir_name)

def calculate_distance(lat1, lon1, lat2, lon2):
    r = 6371.0
    
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)
    
    a = math.sin(delta_phi / 2)**2 + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    
    return r * c

def predict_eta(departure_str, distance_km, speed=60):
    dep_time = datetime.datetime.strptime(departure_str, "%Y-%m-%d %H:%M:%S")
    hours_needed = distance_km / speed
    eta = dep_time + datetime.timedelta(hours=hours_needed)
    return eta

shipments = [
    {
        "id": "TRK-001", 
        "from_lat": 21.0285, "from_lon": 105.8542, 
        "to_lat": 10.8231, "to_lon": 106.6297, 
        "depart": "2026-06-10 08:00:00", 
        "deadline": "2026-06-11 12:00:00"
    },
    {
        "id": "TRK-002", 
        "from_lat": 21.0285, "from_lon": 105.8542, 
        "to_lat": 16.0544, "to_lon": 108.2022, 
        "depart": "2026-06-10 09:30:00", 
        "deadline": "2026-06-10 15:00:00"
    }
]

print("====== HE THONG DIEU PHOI RIKKEI LOGISTICS =======")
create_log_dir("logs")
print("[INFO] Khoi tao he thong luu tru log hanh trinh... Thanh cong.")
print("-" * 75)

for s in shipments:
    d = calculate_distance(s["from_lat"], s["from_lon"], s["to_lat"], s["to_lon"])
    eta = predict_eta(s["depart"], d)
    deadline = datetime.datetime.strptime(s["deadline"], "%Y-%m-%d %H:%M:%S")
    
    print(f"[CHUYEN XE {s['id']}]")
    print(f" + Khoang cach van chuyen: {d:.2f} km")
    print(f" + Thoi gian khoi hanh: {s['depart']}")
    print(f" + Du kien cap ben (ETA): {eta.strftime('%Y-%m-%d %H:%M:%S')}")
    
    if eta <= deadline:
        print(" + Trang thai: AN TOAN (Kip tien do truoc deadline)")
    else:
        deadline_str = deadline.strftime("%H:%M:%S")
        print(f" + Trang thai: CANH BAO (Tre han! Deadline yeu cau luc {deadline_str})")
    print()

print("========================================================")