# portfolio demo - no real passwords or usernames where used 
# Bratz login system program in Python
class Bratz:
  def __init__(self, username, password):
   self.username = username
   self.password = password
# define methods to be individual messages for each Bratz Character  
  def cloe_message(self):
    print("""\033[34mHey Angle!\033[0m welcome back, your so good at sports.\n
I can't believe that you are a member of Bratz!""")

  def sasha_message(self):
    print("""Long time no see \33[33mBunnyBoo!\33[0m\n
I've watched all of your dance videos; you're my role model. Bratz Rule!""")

  def jade_message(self):
    print("""\33[32mCoolKat\33[0m, I love you, your fashion style is unique.
Super Jealous!""")
              
  def yasmin_message(self):
    print("""Hello again \033[95mPrettyPrincess \33[0m, you new song is great.
Also, your awareness about animal rights is fantastic!""")
          
# class with objects that have variables that are  usernames and passwords as attributes 

bratz1 = Bratz("cloe", "Angle22", 24)
bratz2 = Bratz("sasha", "Honeylove345", 56)
bratz3 = Bratz("jade", "JadeJade24", 11)
bratz4 = Bratz("yasmin", "PrettyPrincess24",140)

# title of project 
print("My Bratz LOGIN SYSTEM")
print("++++++++++++++++++++++")

# prompt user for input
username_input = input("Username > ")
password_input = input("Password > ")

# conditions depending on user input determined by if and elif statements

if username_input == bratz1.username and password_input == bratz1.password:
    bratz1.cloe_message()
elif username_input == bratz2.username and password_input == bratz2.password:
    bratz2.sasha_message()
elif username_input == bratz3.username and password_input == bratz3.password:
    bratz3.jade_message()
elif username_input == bratz4.username and password_input == bratz4.password:
    bratz4.yasmin_message()
else:
    print("Intruder!")
