import random
def roll():
    max_value = 6
    min_value = 1
    return  random.randint(min_value, max_value)
    
while True:
    players = input("enter no. of players (2 - 4)")
    if players.isdigit():
        players = int(players)
        if 2 <= players <= 4:
            break
        else:
            print("must be btn 2-4 playeres")
    else:
        print("invalid try again") 

max_score = 50
player_scores = [0 for i in range(players)]
while max(player_scores) < max_score:
    for player_idx in range(players):
        print(f"player no. {player_idx + 1} turn  has started")
        current_score = 0
        while True:
         should_roll = input('would ypu like to roll ,y or n')
         if should_roll.lower() != "y":
            break 
         value = roll()
         if value == 1:
            print("you rolled a 1! turn done")
            break
         else:
            current_score += value 
            
            print(f"you rolled a {value}" )
          
         print(f"your curent score is {current_score}")
        player_scores[player_idx] += current_score   
        print(f"your total score is {player_scores[player_idx] }"  

        
    
    
    

          


