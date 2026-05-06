raw_telemetry = [
    {"id": "TEMP_room_1", "val": 22.0},
    {"id": "TEMP_boiler", "val": 150.0}, # This is an outlier!
    {"id": "HUM_lobby", "val": 45.5}
]

def process_telemetry(telemetry: list[dict[str, str | float]]) -> list[dict[str, str | float]]:
    final_results = [] # The "Shelf"
    
    for element in telemetry:
        # 1. Start with the current ID
        current_id = element["id"]
        
        # 2. Clean it
        if current_id.startswith("TEMP"): 
            clean_id = current_id.removeprefix("TEMP_")
        elif current_id.startswith("HUM"):
            clean_id = current_id.removeprefix("HUM_")
        else:
            clean_id = current_id
            
        # 3. Check for Outliers
        if element["val"] > 100.0 or element["val"] < -50.0:
            clean_id += "_OUTLIER"
            
        # 4. Merge and Store (The 3.9 way)
        # This creates a new dict with the updated ID and keeps the 'val'
        final_results.append(element | {"id": clean_id})
        
    return final_results

print(process_telemetry(raw_telemetry))
    