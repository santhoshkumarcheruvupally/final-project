class PlayerManger:
    def __init__(self, name, age, playlevel, topscore):
        self.name = name
        self.age = age
        self.playlevel = playlevel
        self.topscore = topscore

Players = []

def add_player():
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    playlevel = input("Enter your play of level: ")
    topscore = int(input("Enter your topscore: "))
    Players.append(PlayerManger(name, age, playlevel, topscore))
    print("plyayer added successfuly")
  

def remove_player():
    name = input("Enter your name: ")  
    for i in Players:
        if i.name == name:
            Players.remove(i)
            print(name, "removed successfully")
        else:
            print(name, "not found")

def show_players():
    for s in Players:
        print(s.name, "-", s.age,"years old,", "playlevel -", s.playlevel, "and top score is:", s.topscore)
        print(s)

def filter_player():
    top = 0
    for s in Players:
        if s.topscore >= top:
            top = s.topscore
    print("Top score player is: ", s.name,"-",top)  

def top_n_players():
    n = int(input("Enter how many top players you want: "))
    
    if n > len(Players):
        print("Not their in the list.")
        return

    temp = Players[:]

    for i in range(len(temp)):
        for j in range(i + 1, len(temp)):
            if temp[i].topscore < temp[j].topscore:
                temp[i], temp[j] = temp[j], temp[i]

    print("Top", n, "players are:")
    for i in range(n):
        p = temp[i]
        print(p.name, "-", p.topscore)          
            
while True:
    print("1.Add Player \n2.Remove Player \n3.Show Player \n4.Top Player \n5.Top N \n6.Exit")
    choice = int(input("Enter your number"))
    if choice == 1:
        add_player()
    elif choice == 2:
        remove_player()
    elif choice == 3:
        show_players()
    elif choice == 4:
        filter_player()
    elif choice == 5:
        top_n_players()    
    elif choice == 6:
        print("Enter a valid number")   
    else:
        break