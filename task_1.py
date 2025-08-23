time_list = ('1h 45m,360s,25m,30m 120s,2h 60s')

total_minutes = 0

for entry in time_list.split(","):
    for chunk in entry.split():
        
        if "h" in chunk:
            hours = chunk.replace("h", "")
            total_minutes += int(hours) * 60
            
        elif "s" in chunk:
            seconds = chunk.replace("s", "")
            total_minutes += int(seconds) / 60
            
        elif "m" in chunk:
            minutes = chunk.replace("m", "")
            total_minutes += int(minutes)
            
print(int(total_minutes))
