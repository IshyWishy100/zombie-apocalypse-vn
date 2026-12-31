default preferences.text_cps = 69 #nice

image bg cafe = "bg cafe.webp"

define me = Character("You", color="#02d10c")
define j = Character("Jaya", color="#02d19a")

init python:
    '''
    Format for stats dict:
    stats = {
        'hp': 0, #Health points
        'atk': 0, #Attack damage
        'arm': 0, #Armour points
        'rel': 0 #Relationship points (with the player)
    }
    '''
    class Ally:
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
        
        def lose_rel(self, amount):
            self.rel -= amount

        def gain_rel(self, amount):
            self.rel += amount

        def lose_arm(self, amount):
            self.arm -= amount
        
        def gain_arm(self, amount):
            self.arm += amount

        def lose_atk(self, amount):
            self.atk -= amount

        def gain_atk(self, amount):
            self.atk += amount

    #======= Choices memory vars =======
    book_is_trash = False
    book_is_interesting = False
    shop_searched = False


label start:
    $ jaya = Ally(name="Jaya", stats={
        'hp': 50,
        'atk': 10,
        'arm': 0,
        'rel': 20
    })
    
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
    "But first, a bit of context."
    "{color=#04a102}{font=fonts/Michroma-Regular.ttf}December, 2031{/font}{/color}"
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
            $ jaya.rel -= 2
            j "Gee, thanks."
            me "Why are we here anyway?"
            
        "Ask her why we are here":
            me "In that case..."
            me "Why {i}are{/i} we here?"

    show j normal
    j "Well, apparently there's some kind of event meant to be happening here."
    j "Some kind of book thing..."
    me "Since when were you into books?"
    j "I'm not..."
    show j cunning
    j "But they're giving away free copies of the book! Thought we could snag one!"
    me "Dude, you gotta rethink your morals."
    me "What's it about anyway?"
    j "No clue. But it's called 'How to Survive the Zombie Apocalypse'."
    me "{i}Wow, I wonder what it could possibly be about.{/i}"
    show j laughing
    j "Relax, I was joking!"
    
    menu:
        "'Who reads this anyway?'":
            me "Who reads this trash anyway?"
            $ book_is_trash = True
            show j shrug
            j "Dunno. People that dream about the apocalypse or something."
            j "Anyway, it's written by a scientist, so hopefully they know what they're talking about."
            me "Man, I thought we dropped outta school years ago! More learning??"

        "'It better be good.'":
            me "It better be a damn good guide if we gotta sit through a talk about it for an hour."
            j "Well, it's written by a scientist, so hopefully they know what they're talking about."
            me "Man, I thought we dropped outta school years ago! More learning??"

        "'Sounds pretty interesting.'":
            me "It {i}does{/i} sound pretty interesting though."
            j "Yeah, a scientist wrote it, so they should know what they're talking about."
            me "Man, I thought we dropped outta school years ago! More learning??"

    j "Oh well. At least it won't be as ba-"
    "{color=#02d19a}Jaya{/color} is cut off mid sentence."
    "You both hear screams from outside."
    show j surprised
    j "What the hell is going on out there?"
    me "No clue."
    while True:
        menu:
            "Go outside":
                me "Let's go and check it out."
                j "Agreed."
                jump go_outside
                break

            "Stay inside":
                me "I think we should stay in here. Just to be safe."
                show j mischievous
                j "Aw, don't wanna go out into the scary outside world?"
                me "I'm not tryna get killed, {color=#02d19a}Jaya{/color}."
                j "Fair enough..."
                jump stay_inside
                break

            "Search the shop":
                if shop_searched:
                    j "Dude, we just did this."
                    continue
                $ shop_searched = True
                jump search_shop
                break
    return

label stay_inside:
    