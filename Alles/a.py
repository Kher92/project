import datetime

now = datetime.datetime.now()
datum_str = now.strftime("%y%m%d")
time_str = now.strftime("%H%M")
w = now.strptime("%H")

print(w)