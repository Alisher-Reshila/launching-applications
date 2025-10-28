import subprocess
import time

print("For auto-launch programm file")
print("Your choice? Work-1, Game-2, ChillOut-3")

while True:
    choice = input("\nInput number (1, 2, 3) or 0 for exit: \n>>").strip()
    if choice == '1':
        print("Launch 'work'...")
        time.sleep(1)
        try:
            subprocess.Popen(['open', '-a', 'TextEdit'])
        except:
            print("Failed to open  TextEdit")
    
    elif choice == '2':
        print("Launch 'Game'...")
        time.sleep(1)
        try:
            subprocess.Popen(['open', '-a', 'Calculator'])
        except:
            print("Failed to open  Calculator")

    elif choice == '3':
        print("Launch 'ChillOut'...")
        time.sleep(1)
        try:
            subprocess.Popen(['open', 'https://www.youtube.com'])
        except:
            print("Failed to open YouTube")

    elif choice =='0':
        print("Goodbye")
        break

    else:
        print("Error: input 0, 1, 2 or 3.")