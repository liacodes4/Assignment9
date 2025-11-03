class Person:
    '''
    A class representing a person in a social network.
    Attributes:
        name (str): The name of the person.
        friends (list): A list of friends (Person objects).
    Methods:
        add_friend(friend): Adds a friend to the person's friend list.
   '''
    
    def __init__(self, name):
        self.name = name
        self.friends = []

    def add_friend(self, friend):
        if friend not in self.friends:
            self.friends.append(friend)

class SocialNetwork:
    '''
    A class representing a social network.
    Attributes:
        people (dict): A dictionary mapping names to Person objects.
    Methods:
        add_person(name): Adds a new person to the network.
        add_friendship(person1_name, person2_name): Creates a friendship between two people.
        print_network(): Prints the names of all people and their friends.
    '''
    
    def __init__(self):
        self.people = {}

    def add_person(self, name):
        if name not in self.people:
            self.people[name] = Person(name)

    def add_friendship(self, person1_name, person2_name):
        if person1_name in self.people and person2_name in self.people:
            person1 = self.people[person1_name]
            person2 = self.people[person2_name]
            person1.add_friend(person2)
            person2.add_friend(person1)

    def print_network(self):
        for name, person in self.people.items():
            friends_names = [friend.name for friend in person.friends]
            print(f"{name}: {', '.join(friends_names) if friends_names else 'No friends'}")



# Test your code here

network = SocialNetwork()

#Add people (including a duplicate)
people_names = ["Lia", "Tyler", "Catie", "Diana", "Eve", "Frank", "Lia"]  # "Lia" is duplicate
for name in people_names:
    network.add_person(name)

#Add friendships
friendships = [
    ("Lia", "Tyler"),
    ("Lia", "Catie"),
    ("Tyler", "Diana"),
    ("Catie", "Eve"),
    ("Diana", "Eve"),
    ("Frank", "Lia"),
    ("Frank", "Tyler"),
    ("Catie", "Diana"),
]

for p1, p2 in friendships:
    network.add_friendship(p1, p2)

#Edge case: one person doesn't exist
network.add_friendship("Lia", "George")  #George is not in the network

#Print the network
network.print_network()

#Memo:
#A graph is the best structure for a social network because it naturally represents people as nodes and friendships as edges. 
#This allows easy modeling of mutual and complex relationships. 
#A list or tree would not work as well: a list doesn’t capture connections efficiently, and a tree imposes a hierarchy that doesn’t match how friendships work.

#Adding a person is fast because it’s just a dictionary insertion. 
#Adding a friendship is slightly more complex since both people’s friend lists must be updated, but it remains efficient. 
#Printing the network requires iterating through all nodes and their friends, which scales with the size of the network.

#Overall, using a graph balances simplicity and flexibility. 
#It clearly represents relationships, supports efficient additions, and allows more advanced operations, like finding connections or suggesting friends, which would be difficult with lists or trees.