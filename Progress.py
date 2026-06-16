import time 
beginning = 1725148800
ending = 1735689599 - beginning
current = time.time() - beginning
left = current / (ending/100)
print(f"{left}%")
