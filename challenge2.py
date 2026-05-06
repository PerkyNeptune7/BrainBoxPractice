from zoneinfo import ZoneInfo
from datetime import datetime


default_settings = {
    "protocol": "BACnet",
    "sampling_rate": 60,
    "secure": True
}

mtl_updates = {
    "building_id": "BRAINBOX_MTL_HQ",
    "sampling_rate": 15
}

def generate_site_config(config: dict, updates:dict) -> dict[str, str | int | datetime]:
    merged_config = config | updates
    now_mtl = datetime.now(ZoneInfo("America/Montreal"))
    return merged_config | {"last_updated": now_mtl}

final_config = generate_site_config(default_settings, mtl_updates)
print(final_config)