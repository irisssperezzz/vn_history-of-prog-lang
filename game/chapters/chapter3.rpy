image li = Transform("chapter3/library.png", zoom=1.0)
image analytical_engine = Transform("chapter3/analytical_engine.png")
image lovelace = Transform("chapter3/adalovelace.png", ypos=1.67)

label first_programmer:

    call transition_chap3

    scene li

    show lovelace at right

    "Wait..."

    "The Analytical Engine is not just a calculator!"

    "It can create music, weave patterns, and process ideas!"

    "I must inquire Charles Babbage"

    hide lovelace with fade

    show elek_think:
        xpos -0.3 ypos 0.125 # Start off-screen left
        ease 2 xpos 0 alpha 1.0

    gdansk "huh? Babbage?"
    hide elek_think
    hide li with fade 
    
    scene analytical_engine

    show lovelace at right

    show c_bab at left

    babbage "Oh, good day my dear friend."

    call question4

    ada_love "I must say, your Analytical Engine is quite extraordinary."

    ada_love "It is a tool for imagination itself"

    return

label question4:

    # ada
    menu:
        babbage "This is my associate!, do you know what's her name?"

        "Ada Lovelace":
            babbage "That's correct!"
            ada_love "Greetings to the students!"
        "Ida":
            babbage "That is not the correct answer.\nAgain."
            jump question4
        "Nobita":
            babbage "Close enough.\nTry again my student."
            jump question4
    return
