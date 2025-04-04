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

    gdansk "huh? Babbage?"

    hide elek_think

    hide li with fade
    
    scene analytical_engine

    show lovelace at right

    show c_bab:
        xzoom -1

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
