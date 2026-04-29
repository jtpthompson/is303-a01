'''
Jonathan Thompson
IS 303 - A01

XP Calculator
This program estimates how many gaming sessions are needed to reach a target level.

Inputs:
- Player name (string)
- Current XP (int)
- Target XP (int)
- XP earned per session (int)

Processes:
- Calculate total sessions needed: (target XP - current XP) / XP per session

Outputs:
- Print the player name, target XP, and numbers of sessions needed in a formatted message.
'''

#INPUTS
player_name = input("What is your player's name? ")
current_xp = int(input("How much xp do they currently have? "))
target_xp = int(input("What is they target level of XP you wish for them to attain? "))
xp_per_session = int(input("How much XP do they earn per each playing session? "))

#PROCESSES
sessions_needed = (target_xp-current_xp)/xp_per_session

#OUTPUTS
print(f"To reach {target_xp} amount of XP, you will need to play {player_name} for about {sessions_needed:.1f} more sessions!")