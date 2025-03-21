image analytical_eng = Transform("chapter2/analytical_engine.png", zoom=2.0)
image jac_loom = Transform("chapter2/jacquardloom.png", zoom=2.0)

image blueprint = Transform("chapter2/charlesblueprint.png", zoom=0.8)

image c_bab = Transform("chapter2/charlesbabbage.png", zoom=1.6)
image jac = Transform("chapter2/josephmariejacquard.png", zoom=0.7)

label father_of_computer:

    call transition_chap2

    #inter-chapter: prologue to chap 2
    scene black
    
    show elek_think:
        xpos -0.3 ypos 0.125 # Start off-screen left
        ease 2 xpos 0.2 alpha 1.0 
    
    gdansk '"There."'
    "A machine with gears and axes intertwined. What could it be?"

    scene analytical_eng with fade

    "Entering the room would hardly raise any suspiction, that was all thanks to his uniform. Although darker than that of the fellow gentlemen's jacket, 
    one would hardly suspect a thing as Elek carried a suitcase with him."

    "Enticed by the blueprints, Elek slowed down his steps and occupied himself a seat, listening to the explanation of a man's ambition that involved in discovery of mathematics."

    show elek_think at left:
        linear 0.7 yoffset 50  
        linear 0.7 yoffset 0    # Move up and down

    gdansk '"Secrets of the universe... Mathematics."'
    gdansk '"Abascus? Oh, wait."'

    show elek_think at left:
        linear 1.0 alpha 0.75   # dimming

    show c_bab at right:
        xpos 1.3 # Start off-screen to the right
        ease 2 xpos 0.9 alpha 1.0  # Move in smoothly and stop at the right

    "The speaker in the center gestured over the blueprint, and with pride he went through the technical details on his imaginary device."

    show elek_think at left:
        linear 1.0 alpha 1.0   # dimming
    
    gdansk '"To bardzo skomplikowane... I might have to ask Sanya later." Elek murmured'

    scene analytical_eng with fade

    show elek_think at left:
        linear 1 alpha 0.75

    show c_bab at right:
        xpos 0.9

    babbage "...With that in mind, Think with me: Imagine a machine that can compute without error."

    babbage "A device that will forever change science and industry."

    babbage "Careful calculation and precise designs. Dancing gears in a little twist with a lever"

    call question2

    babbage "Can you already see how this potential bring forth a new age in thinking and analysis?"
    with dissolve
    menu:
        'B-but...':
            show elek_think:
                linear 1 alpha 0.75
            with dissolve
            gdansk "S-Should I tell him? With so little resources right now, and that there aren't so much people who can support his ideas—"
            hide elek_think

            show elek_nervous:
                xpos 0 ypos 0.125
                linear 0.1 alpha 1
                linear 0.05 yoffset 50  
                linear 0.05 yoffset 0    # Move up and down
            babbage "Little one, were you worried about your dreams not being able to be realized?"

            show elek_nervous:
                linear 0.05 yoffset 50  
                linear 0.05 yoffset 0   
                linear 0.02 yoffset 30  
                linear 0.02 yoffset 0   
                linear 0.01 yoffset 15  
                linear 0.01 yoffset 0   
                repeat 6  # Repeat the entire sequence 2 times

            gdansk "A-ah, n-not really? N-No, actually."

            babbage "A-haha! How can we shatter this cocoon of ours, if we decide to stay in this warm bed and not break free and fly?"
            babbage "That look on your face says it all, my fellow good sir. All it takes is a creative mind and a strong dedication, so that the world will one day see you
             burn like the bright stars in the night!"

            show elek:
                xpos 0 ypos 0.125
            with dissolve
            gdansk "I... Thank you Sir."

        'I-I feel it!':
            show elek_happy:
                linear 0.7 yoffset 50  
                linear 0.7 yoffset 0    # Move up and down
            gdansk "And as we wander through this labyrinth of gears... I say, we will discover more answers in the future!"

            babbage "Exactly! The world might not realize its potential right now, but I know very well that this masterpiece will inspire the young like you in the future!"


    #post chapter 2
    scene black

    pause 1

    show elek_happy:
        xpos -0.3 ypos 0.125 # Start off-screen left
        ease 2 xpos 0.2 alpha 1.0 
    

    gdansk 'There! Analytical Engine! Mechanicalized calculations!'

    hide elek_happy
    
    show elek_think:
        xpos 0.2 ypos 0.125 # Start off-screen left

    gdansk "chwilecz - Won't that be very tiring if they are to keep steering it just to calculate something?"

    show elek_think:
        ease 5 xpos 1.2 alpha 0.0 
    'Another breakthorugh in calculation. Elek walked through the dark corridor as the night greeted the thinkers of the time, pondering when will be the other time that humanity will
     create yet another marvels in programming history since the millenia.'

    $ renpy.pause(5, hard=True)
    
    #chap 2.5
    scene white
    with Dissolve(0.2)  
    scene jac_loom with fade
    

    show jac at right:
        xpos 1.3 # Start off-screen to the right
        ease 2 xpos 0.9 alpha 1.0  # Move in smoothly and stop at the right
    
    jacq "These punched cards guide my loom to weave intricate patterns."
    
    jacq "Who would have thought they could inspire machines beyond weaving?"

    show elek_think:
        xpos -0.3 ypos 0.125 # Start off-screen left
        ease 4 xpos 0 alpha 0.75   

    'crossing the "bridge" and landed in another place, Elek hid behind a pillar and overhear a conversation between a person standing in front of a loom, and a group of people
     studying its function'
    "A huge device towered over the group and the man, attracting everyone's eyeballs as they watch the pins running through a card filled with holes"

    call question3

    hide jac
    scene black with fade
    scene jac_loom with fade

    show elek_think:
        xpos -0.3 ypos 0.125 # Start off-screen left
        ease 2 xpos 0 alpha 1.0 

    gdansk "punching cards replacing tedious manual inputs, ciekawe."
    gdansk "At least that would speed up the input process... Wait, isn't that what keyboards are all about?"

    return

label question2:

    show elek_think at left  

    # babbage
    menu:
        babbage "This device... Say, what should I name it?"
        "Boiler Engine":
            show elek_happy at left
            with dissolve

            gdansk '"B-Boiler Engine?"'

            babbage "Nice guess, yet Boiler engine requires fuel, and there is only mechanical power running it.\nAgain."

            hide elek_happy
            with dissolve

            jump question2

        "Analytical Engine":
            'A machine that thinks on its own, where it can give output based on what the user inputs...'
            "Applying Abascus' concepts whlist hastening batches of calculations."
            show elek_happy at left
            with dissolve

            gdansk "Analyzing user inputs... outputting results. A machine looking like an engine..."
            gdansk '"Ah! Analytical Engine!"'

            babbage "Perfect!"

            babbage "Analytical Engine! With a turn of the handle, this machine can think on its own!"

            hide elek_happy
            with dissolve

        "Babbage Engine":

            show elek_happy at left
            with dissolve

            gdansk '"How about... Babbage Engine?"'

            babbage "As glamorous as it would sound.\nHowever, my student. I wish not to mark the new age of humanity with my name."

            hide elek_happy

            show elek_think at left
            with dissolve

            gdansk '"I-I see." Elek murmured.'
            with dissolve

            jump question2
    return

label question3:
    hide elek_think with fade
    show jac at right:
        ease 2 xpos 0.67 alpha 1.0  # Move in smoothly and stop at the right
    # joseph jacquard
    menu:
        jacq "Can you guess what device is behind me?"

        "Jacquard Loom":
            jacq "That's correct!\nI'm glad it is named after me."
        "Clothings Loom":
            jacq "That is not the correct answer.\nAgain."
            jump question3
        "Punching Loom":
            jacq "Close enough.\nTry again my student."
            jump question3
    return