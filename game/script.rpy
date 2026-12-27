image bg cafe = "bg cafe.webp"

define me = Character("You", color="#02d10c")
define j = Character("Jaya", color="#02d19a")

python:
    class Player:
        def __init__(self):
            #get to work on character relationships and points etc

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
        "Insult her"
            me "You're really stupid sometimes, Jaya."
            show j annoyed
            j "Gee, thanks."
            
        ""

    return