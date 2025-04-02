image babylon_place = Transform("chapter1/babylon.png", zoom=2.0)
image greek_place = Transform("chapter1/greek.png", zoom=3)

image pythagoras_image = Transform("chapter1/pythagoras.png", xzoom=-1, ypos=1.67)

label first_computation:

    call transition_chap1

    scene babylon_place

    "In the Babylon, early counting systems like sand and pebbles 
    formed the foundation in making the abacus."

    show pythagoras_image with moveinleft

    "We can see Pythagoras returns to his homeland."

    hide pythagoras_image

    show elek with moveinleft

    "To show what an abacus can do."

    scene greek_place with fade


    show pythagoras_image at right with dissolve:
        ypos 1.67

    c_squared_ab "Behold, this tool from Babylon!"

    call question1

    hide pythagoras_image

# bro trying not to get too much attention; post chap 1
    show elek_nervous with moveinleft
    show elek_nervous:
        linear 0.3 yoffset -50  
        linear 0.3 yoffset 0    # Move up and down

    gdansk '"H-hah! Wiedziałem! Bad idea, ELEK, BAD IDEA!"'
    show elek_nervous:
        linear 1.0 alpha 0.75    # dimming
    "Looking totally different than the crowd, Elek knew it would be a bad idea to observe up close, being able to barely run away from them in his uniform,
    who would know whether or not will he end up in a peril?"

    show elek_nervous:
        ease 0.8 xpos 1.2 alpha 0.0 # Move Elek off-screen to the right, needs to add alpha or else it will conflict with prev elek_nervous and cause this code to not work

    $renpy.pause(0.8)

    hide elek_nervous  
    
    scene black with fade

    "Elek was good with situational awareness due to his combat experience, that brought him enough space to stay away from the spotlight."
    "A purple portal was conjured at the alley, sending Elek to another place. Yet, before stepping in, he pondered:"

    show elek_think with moveinleft
    show elek_think
    gdansk '"Calculate with sticks and stones... Primitive, yet intuitive in that timeline."'

    show elek_think:
        ease 7 xpos 1.2 alpha 0.0 

    
    gdansk '"Mathematics, calculations... Additions, deductions. Guess that is how we do multiplications and divisions by doing a nested adds and minuses, czy to prawda?"'

    

    $renpy.pause(7)

    hide elek_nervous  

    return

label question1:

    # pythagoras
    menu:
        c_squared_ab "What is this tool that I'm holding?"

        "Abacus":
            '"Abacus!" A man in the crowd yelled'
            show pythagoras_image at center:
                ypos 1.67
            c_squared_ab "That's correct!"
            c_squared_ab "With the abacus, we can calculate the secrets of the universe more swiftly than ever before"
        "Stone Cutter":
            '"S-Stone cutter?" An audience in the crowd hesitated in raising his voice'
            c_squared_ab "That is not the correct answer.\nAgain."
            jump question1
        "Beads and Sticks":
            '"Beads and Sticks, speaking of the obvious" A man in white cloth shrugged'
            c_squared_ab "Yes it is.\nTry again my student. Think about its purpose."
            jump question1
    return
