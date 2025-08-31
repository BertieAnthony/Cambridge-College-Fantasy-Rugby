
college_names = ["Christs", "Churchill","Clare", "Clare Hall", "Corpus Christi", "Darwin", "Downing", "Emmanuel", "Fitzwilliam", "Girton",\
                 "Gonville and Caius", "Homerton", "Hughes Hall", "Jesus", "Kings", "Lucy Cavendish", "Magdalene", "Murray Edwards", \
                 "Newnham", "Pembroke", "Peterhouse", "Queens", "Robinson", "Selwyn", "Sidney Sussex", "St Catharines", "St Edmunds",\
                 "St Johns", "Trinity", "Trinity Hall", "Wolfson"]

users = ["Control"]

players = []
backs = []
forwards = []
front_rows = []
second_rows = []
back_rows = []
scrum_halfs = []
fly_halfs = []
centres = []
back_threes = []

points_scored = {"Control" : []}
passwords = {"Control" : "2378"}
front_rows_selected = {"Control" : []}
second_rows_selected = {"Control" : []}
back_rows_selected = {"Control" : []}
scrum_halfs_selected = {"Control" : []}
fly_halfs_selected = {"Control" : []}
centres_selected = {"Control" : []}
back_threes_selected = {"Control" : []}

prices = {}
scores = {}
colleges = {}
positions = {}
selected_by = {}
games_started = {}
trys = {}
potms = {}
dotds = {}
games_played = {}
games_won = {}
two_try_wins = {}
conversions = {}
penalties = {}
yellow_cards = {}
red_cards = {}

total_scores = {}
total_selected_by = {}


games = 0

variables = {
    "users": users,
    "players": players,
    "backs": backs,
    "forwards": forwards,
    "front_rows": front_rows,
    "second_rows": second_rows,
    "back_rows": back_rows,
    "scrum_halfs": scrum_halfs,
    "fly_halfs": fly_halfs,
    "centres": centres,
    "back_threes": back_threes,
    "points_scored": points_scored,
    "passwords": passwords,
    "front_rows_selected": front_rows_selected,
    "second_rows_selected": second_rows_selected,
    "back_rows_selected": back_rows_selected,
    "scrum_halfs_selected": scrum_halfs_selected,
    "fly_halfs_selected": fly_halfs_selected,
    "centres_selected": centres_selected,
    "back_threes_selected": back_threes_selected,
    "prices": prices,
    "scores": scores,
    "colleges": colleges,
    "positions": positions,
    "selected_by": selected_by,
    "games_started": games_started,
    "trys": trys,
    "potms": potms,
    "dotds": dotds,
    "games_played": games_played,
    "games_won": games_won,
    "two_try_wins": two_try_wins,
    "conversions": conversions,
    "penalties": penalties,
    "yellow_cards": yellow_cards,
    "red_cards": red_cards,
    "games": games
}

def player_statistics(action):
    print()
    print()
    print(action)
    print("£", prices[action], sep = "")
    print("Position:", positions[action])
    print("College:", colleges[action])
    print()
    print("Statistics: ")
    print("Total points scored:", sum(scores[action]))
    print("Selected by (%):", (selected_by[name] / len(users)))
    if games != 0:
        print("Games started (%) =", (games_started[action] / games))
        print("Games played (%) =", (games_played[action] / games))
    print("Games won:", games_won[action])
    print("Games won by two tries or more:", two_try_wins[action])
    print("Trys:", trys[action])
    print("Player of the Match awards:", potms[action])
    print("Dick of the Day awards:", dotds[action])
    print("Penalties converted:", penalties[action])
    print("Conversions:", conversions[action])
    print("Yellow Cards:", yellow_cards[action])
    print("Red Cards:", red_cards[action])
    print()
    print()
        
def create_data(person):
    users.append(name)
    passwords[name] = password
    points_scored[name] = []
    front_rows_selected[name] = []
    second_rows_selected[name] = []
    back_rows_selected[name] = []
    scrum_halfs_selected[name] = []
    fly_halfs_selected[name] = []
    centres_selected[name] = []
    back_threes_selected[name] = []
    if person == "yes":
        players.append(name)
        prices[name] = 10
        scores[name] = []
        colleges[name] = college
        positions[name] = position
        selected_by[name] = []
        games_started[name] = []
        trys[name] = []
        potms[name] = []
        dotds[name] = []
        games_played[name] = []
        games_won[name] = []
        two_try_wins[name] = []
        conversions[name] = []
        penalties[name] = []
        yellow_cards[name] = []
        red_cards[name] = []
        if position < 9:
            forwards.append(name)
            if position < 4:
                front_rows.append(name)
            elif position < 6:
                second_rows.append(name)
            else:
                back_rows.append(name)
        else:
            backs.append(name)
            if position == 9:
                scrum_halfs.append(name)
            elif position == 10:
                fly_halfs.append(name)
            elif position in [12, 13]:
                centres.append(name)
            else:
                back_threes.append(name)

def create_name():
    global name
    try:
        name = input("Full name: ")
        if name in users:
            print()
            print("This name is already taken.")
            action = input("Would you like to log in instead? 'yes' or 'no' ")
            if action == 'yes':
                log_in()
            else:
                print()
                create_name()
    except:
        print()
        print("Something went wrong. Please try again.")
        print()
        create_name()

def create_password():
    global password
    try:
        password = input("Password: ")
        confirm_password = input("Confirm password: ")
        if password != confirm_password:
            print()
            print("Those passwords did not match.")
            print("Please try again.")
            print()
            create_password()
    except:
        print()
        print("Something went wrong.")
        print("Please try again.")
        print()
        create_password()

def create_player():
    global person
    try:
        print()
        person = input("Do you play for a college team? 'yes' or 'no' ")
        if person not in ("yes", "no"):
            print()
            print("You did not enter 'yes' or 'no'.")
            print("Please try again.")
            create_player()
    except:
        print()
        print("Something went wrong.")
        print("Please try again.")
        print()
        create_player()
    
def create_college(person):
    global college
    try:
        if person == "yes":
            print("What college are you in? ")
            print("Here is the list of colleges to choose from:")
            print(college_names)
            college = input("What college are you in? ")
            if college not in college_names:
                print()
                print("Your input was not recognised.")
                print("Please try again.")
                print()
                create_college(person)
    except:
        print()
        print("Something went wrong.")
        print("Please try again.")
        print()
        create_college(person)

def create_position(person):
    global position
    try:
        if person == "yes":
            position = int(input("What number position are you? "))
            if position not in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]:
                print()
                print("You are only allowed to enter numbers between 1 and 15.")
                print("Please try again.")
                print()
                create_position(person)
    except:
        print()
        print("Something went wrong.")
        print("Please try again.")
        print()
        create_position(person)
    
def sign_up():
    print()
    create_name()
    create_password()
    create_player()
    create_college(person)
    create_position(person)
    create_data(person)
    log_in()

def input_name():
    global name
    name = input("Full name: ")
    if name not in users:
        print()
        print("That is not a name in our database.")
        action = input("Would you like to sign up? 'yes' or 'no' ")
        if action == "yes":
            print()
            sign_up()
        else:
            input_name()

def input_password():
    global password
    password = input("Password: ")
    
def log_in():
    global user
    print()
    print("Welcome to the log in page!")
    print()
    input_name()
    input_password()
    if password != passwords[name]:
        print()
        print("That password is incorrect.")
        action = input("Would you like to try again? 'yes' or 'no' ")
        if action == 'no':
            print()
            home_page()
        else:
            print()
            log_in()
    else:
        print()
        print("You have correctly logged in as", name)
        user = name
        team_page()

def home_page():
    print()
    print("Home Page")
    print("Created by Bertie Anthony (St Catharine's)")
    print()
    print()
    action = input("Enter: 'log in', or 'sign up' ")
    if action == "log in":
        print()
        log_in()
    elif action == "sign up":
        print()
        sign_up()
    else:
        print()
        print("Your command was not recognised.")
        home_page()

def team_page():
        for x in range(40):
            print()
        if user == "Control":
            control_page()

        else:
            print("Welcome to your team page.                                           Produced by Bertie Anthony (St Catharine's)")
            print("User:", user)
            print()
            print()
            for x in range(len(front_rows_selected[user])):
                print(front_rows_selected[user][x], end = " " * (20 - len(front_rows_selected[user][x])))
            print("Your second row is:", second_rows_selected[user])
            print("Your back row is:", back_rows_selected[user])
            print("Your scrum half is:", scrum_halfs_selected[user])
            print("Your fly half is:", fly_halfs_selected[user])
            print("Your centres are:", centres_selected[user])
            print("Your back 3 is:", back_threes_selected[user])
            print()
            enter_action()

def enter_action():
    global action, user
    print("Please enter one of these things:")
    print("team page")
    print("information")
    print("add player")
    print("remove player")
    print("log out")
    action = input()
    if action == "team page":
        team_page()
    elif action == "remove player":
        remove_player()
    elif action == "log out":
        user = ""
        home_page()  
    elif action == "inforamtion":
        player = input("Player name: ")
        if player in players:
            player_statistics(player)
            enter_action()
        else:
            print("That name was not recognised.")
            print()
            enter_action()
    elif action == "add player":
        print("Would you like a: 'front row', 'second row', 'back row', 'scrum half', 'fly half', 'centre', or 'back three'.")
        position = input()
        if position == "front row":
            while len(front_rows_selected[user]) == 3:
                print("You have already selected three front rows.")
                remove_player()
            print()
            print("Here is a list of the players you can put in and their prices:")
            for player in front_rows:
                print(player)
                print("£", prices[player], sep = "")
                print()
            print("Would you like more information on any of these players?")
            info = input("'yes', or 'no': ")
            while info != "no":
                if info == "yes":
                    name = input("Who would you like information about? ")
                    if name in players:
                        player_statistics(name)
                        print("Would you like more information on any more players?")
                        info = input("'yes', or 'no': ")
                    else:
                        print("That name was not recognised.")
                else:
                    print("Your input was not recognised.")
                    print()
                    print("Would you like more information on any of these players?")
                    info = input("'yes', or 'no': ")
            player = input("Which player would you like to select? ")
            while player not in front_rows:
                print("That player was not recognised.")
                player = input("Which player would you like to select? ")
            if player in front_rows:
                print("You have selected", player)
                front_rows_selected[user].append(player)

        if position == "second row":
            while len(second_rows_selected[user]) == 2:
                print("You have already selected two second rows.")
                remove_player()
            print()
            print("Here is a list of the players you can put in and their prices:")
            for player in second_rows:
                print(player)
                print("£", prices[player], sep = "")
                print()
            print("Would you like more information on any of these players?")
            info = input("'yes', or 'no': ")
            while info != "no":
                if info == "yes":
                    name = input("Who would you like information about? ")
                    if name in players:
                        player_statistics(name)
                        print("Would you like more information on any more players?")
                        info = input("'yes', or 'no': ")
                    else:
                        print("That name was not recognised.")
                else:
                    print("Your input was not recognised.")
                    print()
                    print("Would you like more information on any of these players?")
                    info = input("'yes', or 'no': ")
            player = input("Which player would you like to select? ")
            while player not in second_rows:
                print("That player was not recognised.")
                player = input("Which player would you like to select? ")
            if player in second_rows:
                print("You have selected", player)
                second_rows_selected[user].append(player)

        if position == "back row":
            while len(back_rows_selected[user]) == 3:
                print("You have already selected three back rows.")
                remove_player()
            print()
            print("Here is a list of the players you can put in and their prices:")
            for player in back_rows:
                print(player)
                print("£", prices[player], sep = "")
                print()
            print("Would you like more information on any of these players?")
            info = input("'yes', or 'no': ")
            while info != "no":
                if info == "yes":
                    name = input("Who would you like information about? ")
                    if name in players:
                        player_statistics(name)
                        print("Would you like more information on any more players?")
                        info = input("'yes', or 'no': ")
                    else:
                        print("That name was not recognised.")
                else:
                    print("Your input was not recognised.")
                    print()
                    print("Would you like more information on any of these players?")
                    info = input("'yes', or 'no': ")
            player = input("Which player would you like to select? ")
            while player not in back_rows:
                print("That player was not recognised.")
                player = input("Which player would you like to select? ")
            if player in back_rows:
                print("You have selected", player)
                back_rows_selected[user].append(player)
                
        if position == "scrum half":
            while len(scrum_halfs_selected[user]) == 1:
                print("You have already selected one scrum half.")
                remove_player()
            print()
            print("Here is a list of the players you can put in and their prices:")
            for player in scrum_halfs:
                print(player)
                print("£", prices[player], sep = "")
                print()
            print("Would you like more information on any of these players?")
            info = input("'yes', or 'no': ")
            while info != "no":
                if info == "yes":
                    name = input("Who would you like information about? ")
                    if name in players:
                        player_statistics(name)
                        print("Would you like more information on any more players?")
                        info = input("'yes', or 'no': ")
                    else:
                        print("That name was not recognised.")
                else:
                    print("Your input was not recognised.")
                    print()
                    print("Would you like more information on any of these players?")
                    info = input("'yes', or 'no': ")
            player = input("Which player would you like to select? ")
            while player not in scrum_halfs:
                print("That player was not recognised.")
                player = input("Which player would you like to select? ")
            if player in scrum_halfs:
                print("You have selected", player)
                scrum_halfs_selected[user].append(player)

        if position == "fly half":
            while len(fly_halfs_selected[user]) == 1:
                print("You have already selected a fly half.")
                remove_player()
            print()
            print("Here is a list of the players you can put in and their prices:")
            for player in fly_halfs:
                print(player)
                print("£", prices[player], sep = "")
                print()
            print("Would you like more information on any of these players?")
            info = input("'yes', or 'no': ")
            while info != "no":
                if info == "yes":
                    name = input("Who would you like information about? ")
                    if name in players:
                        player_statistics(name)
                        print("Would you like more information on any more players?")
                        info = input("'yes', or 'no': ")
                    else:
                        print("That name was not recognised.")
                else:
                    print("Your input was not recognised.")
                    print()
                    print("Would you like more information on any of these players?")
                    info = input("'yes', or 'no': ")
            player = input("Which player would you like to select? ")
            while player not in fly_halfs:
                print("That player was not recognised.")
                player = input("Which player would you like to select? ")
            if player in fly_halfs:
                print("You have selected", player)
                fly_halfs_selected[user].append(player)

        if position == "centre":
            while len(centres_selected[user]) == 2:
                print("You have already selected two centres.")
                remove_player()
            print()
            print("Here is a list of the players you can put in and their prices:")
            for player in centres:
                print(player)
                print("£", prices[player], sep = "")
                print()
            print("Would you like more information on any of these players?")
            info = input("'yes', or 'no': ")
            while info != "no":
                if info == "yes":
                    name = input("Who would you like information about? ")
                    if name in players:
                        player_statistics(name)
                        print("Would you like more information on any more players?")
                        info = input("'yes', or 'no': ")
                    else:
                        print("That name was not recognised.")
                else:
                    print("Your input was not recognised.")
                    print()
                    print("Would you like more information on any of these players?")
                    info = input("'yes', or 'no': ")
            player = input("Which player would you like to select? ")
            while player not in centres:
                print("That player was not recognised.")
                player = input("Which player would you like to select? ")
            if player in centres:
                print("You have selected", player)
                centres_selected[user].append(player)

        if position == "back three":
            while len(back_threes_selected[user]) == 3:
                print("You have already selected three back three players.")
                remove_player()
            print()
            print("Here is a list of the players you can put in and their prices:")
            for player in back_threes:
                print(player)
                print("£", prices[player], sep = "")
                print()
            print("Would you like more information on any of these players?")
            info = input("'yes', or 'no': ")
            while info != "no":
                if info == "yes":
                    name = input("Who would you like information about? ")
                    if name in players:
                        player_statistics(name)
                        print("Would you like more information on any more players?")
                        info = input("'yes', or 'no': ")
                    else:
                        print("That name was not recognised.")
                else:
                    print("Your input was not recognised.")
                    print()
                    print("Would you like more information on any of these players?")
                    info = input("'yes', or 'no': ")
            player = input("Which player would you like to select? ")
            while player not in back_threes:
                print("That player was not recognised.")
                player = input("Which player would you like to select? ")
            if player in back_threes:
                print("You have selected", player)
                back_threes_selected[user].append(player)
        team_page()
    else:
        print("Your input was not recognised.")
        enter_action()

def remove_player():
    remove = input("Who would you like to remove? ")
    if remove in front_rows_selected[user]:
        print(remove, "has been removed from your front row.")
        for x in range(len(front_rows_selected[user])):
            if front_rows_seected[user][x] == remove:
                del front_rows_selected[user][x]
    elif remove in second_rows_selected[user]:
        print(remove, "has been removed from your second row.")
        for x in range(len(second_rows_selected[user])):
            if second_rows_seected[user][x] == remove:
                del second_rows_selected[user][x]
    elif remove in back_rows_selected[user]:
        print(remove, "has been removed from your back row.")
        for x in range(len(back_rows_selected[user])):
            if back_rows_seected[user][x] == remove:
                del back_rows_selected[user][x]
    elif remove in scrum_halfs_selected[user]:
        print(remove, "has been removed from your scrum half.")
        for x in range(len(scrum_halfs_selected[user])):
            if scrum_halfs_seected[user][x] == remove:
                del scrum_halfs_selected[user][x]
    elif remove in fly_halfs_selected[user]:
        print(remove, "has been removed from your fly half.")
        for x in range(len(fly_halfs_selected[user])):
            if fly_halfs_seected[user][x] == remove:
                del fly_halfs_selected[user][x]
    elif remove in centres_selected[user]:
        print(remove, "has been removed from your centres.")
        for x in range(len(centres_selected[user])):
            if centres_seected[user][x] == remove:
                del centres_selected[user][x]
    elif remove in back_threes_selected[user]:
        print(remove, "has been removed from your back three.")
        for x in range(len(back_threes_selected[user])):
            if back_threes_seected[user][x] == remove:
                del back_threes_selected[user][x]
    else:
        print("They were not found in your team and no one has been removed")
        print("Please try again")
        remove_player()

def genereate_data():
    global total_users, total_players, total_backs, total_forwards
    total_users = len(users)
    total_players = len(players)
    total_backs = len(backs)
    total_forwards = len(forwards)
    total_front_rows = len(front_rows)
    total_second_rows = len(second_rows)
    total_back_rows = len(back_rows)
    total_scrum_halfs = len(scrum_halfs)
    total_fly_halfs = len(fly_halfs)
    total_centres = len(centres)
    total_back_threes = len(back_threes)
    
    generate_points_scored()
    # finish

def generate_total_points_scored():
    for player in players:
        total_points_scored[player]
    #finish
    
def control_page():
    print("Welcome to the control page")
    print()
    action = input("Would you like to 'see' the data or 'edit' the data, 'update' the data, or log out? ")
    while action not in ["see", "edit", "log out", "update"]:
        print("Incorrect input.")
        action = input("Would you like to 'see' the data or 'edit' the data, or log out? ")
    if action == "see":
        see = input("Which variable would you like to see? ")
        while see not in variables:
            print("Invalid choice.")
            print("Here are the variables you are able to see: ")
            print(variables.keys())
            see = input("Which variable would you like to see? ")
        if see in variables:
            print(variables[see])
        control_page()
    elif action == "edit":
        edit = input("Which variable would you like to edit? ")
        while edit not in variables:
            print("Invalid choice.")
            print("Here are the variables you are able to see: ")
            print(variables.keys())
            edit = input("Which variable would you like to edit? ")
        if edit in variables:
            print(variables[edit])
            act = input("Would you like to 'change', 'delete', or 'create' the data? ")
            while act not in ["change", "delete", "create"]:
                print("Incorrect input")
                act = input("Would you like to 'change', 'delete', or 'create' the data? ")
            if act == "change":
                if type(variables[edit]) is dict:
                    print("This is a dictionary")
                    word = input("What is the key of the thing you want to change? ")
                    while word not in variables[edit]:
                        print("This key was not found.")
                        word = input("What is the key of the thing you want to change? ")
                    print("It is currently:")
                    print(variables[edit][word])
                    print()
                    print("What would you like to change it to?")
                    new=input()
                    variables[edit][word] = new
                if type(variables[edit]) is list:
                    print("This is a list.")
                    print("You cannot change the elements of a list, only delete or create them.")
                if type(variables[edit]) is int:
                    print("This is an integer.")
                    num = int(input("What would you like to change it to? "))
                    variables[edit] = num
                if type(variables[edit]) is list:
                    print("This is a float.")
                    word = input("What would you like to change it to? ")

            if act == "delete":
                if type(variables[edit]) is dict:
                    print("This is a dictionary")
                    word = input("What is the key of the thing you want to delete? ")
                    while word not in variables[edit]:
                        print("This key was not found")
                        word = input("What is the key of the thing you want to delete? ")
                    del variables[edit][word]
                elif type(variables[edit]) is list:
                    print("This is a list.")
                    elem = input("What do you want to delete from the list? ")
                    for numbers in range(len(variables[edit])):
                        if elem == variables[edit][numbers]:
                            del variables[edit][numbers]
                            print("This has been deleted")
                else:
                    print("You cannot delete this.")

            if act == "create":
                if type(variables[edit]) is dict:
                        print("This is a dictionary")
                        word = input("What is the key of the thing you want to create? ")
                        other_word = input("What is the definition you want to create? ")
                        variables[edit][word] = other_word
                elif type(variables[edit]) is list:
                        print("This is a list")
                        word = input("What dp you want to add to the list? ")
                        variables[edit].append(word)
                else:
                    print("You cannot create data here")
        
        control_page()

    elif action == "update":
        print()
        print
            
    elif action == "log out":
        user = ""
        home_page()
        
home_page()
