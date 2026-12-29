image bg cafe = "bg cafe.webp"

define me = Character("You", color="#02d10c")
define j = Character("Jaya", color="#02d19a")

python:
    '''
    Format for stats dict:
    stats = {
        'hp': 0, #Health points
        'atk': 0, #Attack damage
        'arm': 0, #Armour points
        'rel': 0 #Relationship points (with the player)
    }
    '''
    class Character:
        def __init__(self, name: str, stats: dict):
            self.name = name
            self.stats = stats
            self.hp = stats['hp'] #Health points
            self.atk = stats['atk'] #Attack damage
            self.arm = stats['arm'] #Armour strength
            self.rel = stats['rel'] #Relationship points (with the player)

        def take_damage(self, dmg):
            if ((self.hp + self.arm) - dmg) > 0:
                self.hp += self.arm
                self.hp -= dmg
            else:
                self.hp = 0
        
        def heal(self, amount):
            self.hp += amount
        
        def attack(self, target):
            if ((target.hp + target.arm) - self.atk) > 0:
                target.hp += target.arm
                target.hp -= self.atk
            else:
                target.hp = 0

label start:
    "The year is 2032. A virus has just broken out from a high security research facility in London, England."
    "This virus makes anyone infected exhibit symptoms of zombification."
    "In other words, the zombie apocalypse has just started."
    "Any direct skin contact with an infected person's mouth (including saliva, tongues and teeth) leads to immediate and uncontrollable infection."
    "There is no known cure."
    "You, the hero of this story, must do whatever it takes to stay alive."
    pause 2.0
    scene bg cafe
    with fade

    pause 2.0
    "It all started on a rainy day in November..."
    show j coffee
    j "Dude, this coffee is shit."
    j "Why did we come here again?"
    me "You literally suggested this place."
    
    show j surprised
    j "..."
    show j oops
    j "...oh yeah!"
    menu:
        "Insult her":
            me "You're really stupid sometimes, Jaya."
            show j annoyed
            j "Gee, thanks."
            
        "Ask her a question":
            me "In that case..."
            me "Why {i}are{i} we here?"

    return