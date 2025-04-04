image li = "chapter3/library.png"
image analytical_engine = "chapter2/analytical_engine.png"
image lovelace = "chapter3/ada_lovelace.png"

label first_programmer:

    call transition_chap3

    scene li

    show lovelace at right

    ada_love "Wait..."

    ada_love "The Analytical Engine is not just a calculator!"

    ada_love "It can create music, weave patterns, and process ideas!"

    ada_love "I must inquire Charles Babbage"

    hide lovelace with fade

    show elek_think:
        xpos -0.3 ypos 0.125 # Start off-screen left
        ease 2 xpos 0 alpha 1.0

    gdansk "huh? Babbage? As in the man who prototyped the Analytical Engine?"

    gdansk "Oh, so I ended up in the library... Hmm, Let's see, Elek, Let's see..."

    "Having himself teleported to a future setting, he was quite amazed by the arrays of books neatly stored inside these mahogany shelves. Picking a number of books from them,
     Elek learnt how far mathematics brought forth new ages for humanity over the millenia."

    hide elek_think

    hide li with fade
    
    scene analytical_engine

    show lovelace at right

    show c_bab:
        xzoom -1

    babbage "Oh, good day my dear friend."

    ada_love "I must say, your Analytical Engine is quite extraordinary. It is a tool for imagination itself!"

    ada_love "And with its beauty, I am so compelled to come up with these algorithms"

    babbage "Excellent! Oh, wasn't he..."

    #elek greets
    show c_bab:
        ease 2 xpos 0.25
    show elek_happy:
        xpos -0.4 ypos 0.125 # Start off-screen left

    show elek_happy:
        ease 2 xpos 0 
    "What seemed like yesterday, in fact, was a long time passed. As gazes of both men met, Elek quickly approached and shook his hands."

    

    gdansk "It has been a while, Mister Babbage."

    babbage "Mister E-Elek, Yes? Indeed, it has been a while. Lovelace, this is Elek"

    show elek_happy:
                xpos 0 ypos 0.125
                linear 0.1 alpha 1
                linear 0.05 yoffset 50  
                linear 0.05 yoffset 0    # Move up and down
    gdansk "My pleasure to meet you, Miss Lovelace."

    ada_love "Me too, young one."

    ada_love "So as we previously discussed. I have found out the beauty in his Analytical Engine."

    ada_love "Just like how the Jacquard-loom weaved leaves and flowers, this beauty weaves algebraic patterns."
    #elek comments
    show elek_happy:
        linear 1 alpha 0.75
    call question4

    ada_love "Like writing poem, isn't it true that one must utilize creativity and logic, weaving the
             poems that pull at one's heartstrings?"
    ada_love "Likewise, if we do not put these into good use, then how can we allow the world to recognize its beauty?"

    "Looking at the scripts, Babbage would chuckle in full astonishment. Showing her his gratitude, he rested the scripts next to his prototype, shaking Lovelace's hands."

    babbage "Your efforts in giving shape to my creation... Words cannot express my utmost gratitude in allowing more people to see its potentials!"

    scene black with fade

    hide elek_happy
    show elek_think
    with dissolve

    "......"
    "..."

    "Staying for another hour to hear out Lovelace's elaboration on the understanding of the Analytical Engine, Elek would learn so much on manifesting abstract ideas with mathematical equations and symbols."
    gdansk "Now, if this is true, then people would eventually find some use in all of these, no?"

    return

label question4:

    # ada
    menu:
        "Writing all of these... Isn't it hard?":
            hide elek_happy 
            show elek_think at left
            with dissolve
            gdansk "Isn't it hard and tedious to describe the use of the Analytical Engine?"
            ada_love "That's correct! Writing it was no easy task."
            $ KP += 1 #receive KP
            $ renpy.restart_interaction()  # Refresh the UI so animation plays
            "inspired by the words of the lady, Elek seemed to be stuck in a thought, recalling the books he had read and beginning to see patterns in between numbers and texts..."
            "Through this realization, Elek wished that he could put this idea into good use in the future"
        "Truly, a masterpiece it is!":
            show elek_happy:
                linear 1 alpha 1
            gdansk "A beautiful machine it is indeed!"
            gdansk "I see how the pieces come together as this mathematic loom weaves."
    return
