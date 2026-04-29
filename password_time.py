'''
Jonathan Thompson
IS 303 - A01

Password Time Calculator
This program estimates how long a brute-force attack would take to crack a password

Inputs:
- Username (string)
- Password Length (int)
- Character Set size (int)
- Guesses per second (int)

Processes:
- Calculate number of Combinations: character set size ^ password length
- Calculate amount of seconds til password cracked: combinations/guesses per second (1 billion)
- Calculate hours, minutes, and seconds from total seconds


Outputs:
- Print the username, password length, total number of combinations, and total time to crack the password in a formatted message.
'''

# INPUTS
username = input("what is your username? ")
password_length = int(input("How many characters is your password? "))
character_set_size = int(input("Does your password use upper and lower case letters? If yes, enter 62. If no, enter 26. "))
guesses_per_sec = 1000000000


#PROCESSES
combinations = character_set_size**password_length
total_sec = combinations/guesses_per_sec

total_min = int(total_sec // 60)
total_hours = int(total_min // 60)
min_left = int(total_min % 60)
sec_left = int(total_sec % 60)

#OUTPUTS
print(f"Username: {username} | Password length: {password_length} | Number of possible combinations:{combinations}")
print(f"Time needed to crack password: {int(total_sec)} seconds or {total_hours} hours {min_left} minutes and {sec_left} seconds")