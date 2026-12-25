#Q19.Create a class Player with name.Create a class Teamthat contains multiple players.
#Add a method to display team members

class Player:
    def __init__(self,name):
        self.name = name

class Team:
    def __init__(self,players):
        self.players = players

    def display(self):
        for p in self.players:
            print(p.name)

p1 = Player("Dhoni")
p2 = Player("Rohit")
p3 = Player("Virat")


t = Team([p1,p2,p3])
t.display()