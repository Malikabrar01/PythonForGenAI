class Team:
    def __init__(self , member):
        self.member = member

    def __len__(self):
        return len(self.member)

    def __getitem__(self , index):
        return self.member[index]
    
    def __str__(self):
        return f"Team members: {', '.join(self.member)}"

    def __repr__(self):
        return f"Team({self.member})"

my_team = Team(["Alice", "Bob", "Charlie"])
print(len(my_team))  # Output: 3
print(my_team[1])    # Output: Bob
print(my_team)       # Output: Team members: Alice, Bob, Charlie
print(repr(my_team))  # Output: Team(['Alice', 'Bob', 'Charlie'])