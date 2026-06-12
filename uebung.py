#kleine übung 

datei = "log.txt"

with open(datei, "r", encoding="utf-8") as file:
    zeilen = file.readlines()

error_count = 0 
warning_count = 0

for zeile in zeilen:
    if "ERROR" in zeile:
        error_count += 1
    elif "WARNING" in zeile:
        warning_count += 1

print("Log Auswertung")
print("Error: ", error_count)
print("WARNING: ", warning_count)