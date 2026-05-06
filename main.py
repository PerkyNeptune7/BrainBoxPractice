raw_logs = ["DEBUG_temperature_stable", "ERROR_sensor_timeout", "DEBUG_unit_restarted"]
system_status = {"version": "2.1.0", "location": "Montreal_HQ"}

def format_logs(logs: list[str], system_status: dict): 
    final_output = []
    for log in logs:
        if log.startswith("DEBUG"):
            clean_msg = log.removeprefix("DEBUG_")
        elif log.startswith("ERROR"):
            clean_msg = log.removeprefix("ERROR_")
        else:
            clean_msg = log

        log_dict = {"message": clean_msg}
        merged_entry = system_status | log_dict
        final_output.append(merged_entry)
    return final_output

formatted = format_logs(raw_logs, system_status)
for entry in formatted:
    print(entry)