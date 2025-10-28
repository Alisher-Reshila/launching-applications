import subprocess
import time
import os


file_name = input("Что ищем?\n>> ")

promt = """ Введи сколько часов назад был создан файл (+ -), 
или пустой ввод для любого промежутка времени.
>>"""

time_stamp = int(input(promt) or 0) *3600
time_now = time.time()
path = "/"
matches = []

for address, dirs, files in os.walk(path):
    for file in files:
        if file != file_name:
            continue 

        full_path = os.path.join(address, file)

        if os.path.islink(full_path):
            continue
        
        if time_stamp:
            if time_now - os.path.getctime(full_path) < abs(time_stamp):
                matches.append(full_path)
        else:
            matches.append(full_path)
            

if not matches:
    print("file not found")
    
elif len(matches) == 1:
    print("Open:", matches[0])
    subprocess.run(["open", matches[0]])

else:
    print("found too many files:")
    count = 0
    for i in matches:
        print(f"{count}: {i}")
        count += 1

    print("choice file for open:")
    choice =int(input().strip())

    if 0 <=choice < len(matches):
        print("Started:", matches[choice])
        subprocess.run(["open", matches[choice]])

    else:
        print("Uncorrect choice")
