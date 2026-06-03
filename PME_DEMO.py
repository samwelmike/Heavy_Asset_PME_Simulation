# =====================================================================
# SIDE A: PASS BY VALUE (Delayed Alerts - The Truck Catches Fire)
# =====================================================================
truck_value = {"id": "CAT-797", "temp": 115, "status": "RUNNING"}

def monitor_value(asset_copy):
    # Creates a duplicate in memory (wastes critical seconds)
    if asset_copy["temp"] + 10 > 120:
        asset_copy["status"] = "EMERGENCY_SHUTDOWN"

# Passing a duplicate using .copy()
monitor_value(truck_value.copy()) 

print("--- SIDE A (Pass by Value) ---")
print("Truck Status:", truck_value["status"]) 
# OUTPUT: RUNNING (Alert trapped in the copy, truck fails!)


# =====================================================================
# SIDE B: PASS BY REFERENCE (Zero Latency - Saves the Asset)
# =====================================================================
truck_ref = {"id": "CAT-797", "temp": 115, "status": "RUNNING"}

def monitor_reference(asset_ref):
    # Modifies the master asset state in the RAM instantlyp
    if asset_ref["temp"] + 10 > 120:
        asset_ref["status"] = "EMERGENCY_SHUTDOWN"

# Passing the direct memory reference (Pass by Reference)
monitor_reference(truck_ref) 

print("\n--- SIDE B (Pass by Reference) ---")
print("Truck Status:", truck_ref["status"]) 
# OUTPUT: EMERGENCY_SHUTDOWN (Alerts triggered in zero second! )