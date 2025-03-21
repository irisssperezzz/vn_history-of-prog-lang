# History for the Abacus 

image babylon_place = Transform("chapter1/babylon.png", zoom=2.0)
image greek_place = Transform("chapter1/greek.png", zoom=3)

image pythagoras_image = Transform("chapter1/pythagoras.png", xzoom=-1, ypos=1.67)

label first_computation:

    call transition_chap1

    scene babylon_place

    "In the Babylon, early counting systems using sand and pebbles 
    is the foundation in making the abacus."

    show pythagoras_image with moveinleft

    "We can see Pythagoras returns to his homeland."

    hide pythagoras_image

    "To show what an abacus can do."

    scene greek_place

    show pythagoras_image at right with dissolve:
        ypos 1.67

    c_squared_ab "Behold, this tool from Babylon!"

    call question1

    return

label question1:

    # pythagoras
    menu:
        c_squared_ab "What is this tool that I'm holding?"

        "Abacus":
            show pythagoras_image at center:
                ypos 1.67
            c_squared_ab "That's correct!"
            c_squared_ab "With the abacus, we can calculate the secrets of the universe more swiftly than ever before"
            c_squared_ab "Now it's time for you to move forward to your journey."
        "Stone Cutter":
            c_squared_ab "That is not the correct answer.\nAgain."
            jump question1
        "Beads and Sticks":
            c_squared_ab "Close enough.\nTry again my student."
            jump question1
    return
