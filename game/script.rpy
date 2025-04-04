# The script of the game goes in this file.

# The game starts here.

init:
    image black = Solid((0, 0, 0, 255))
    image white = Solid("#ffffff")
    image elek = Transform("Elek_idle.png", zoom = 0.27)
    image elek_nervous = Transform("Elek_nervous.png", zoom = 0.27)
    image elek_think = Transform("Elek_think.png", zoom = 0.27) 
    image elek_happy = Transform("Elek_happy.png", zoom = 0.27)

init python:
    KP = 0  #knowledge points. Obtaining it would cause different outputs in the story
    #animation when user gets KP
transform kp_animation:
    ease 0.2 zoom 1.5  # Briefly grow in size
    ease 0.2 zoom 1.0  # Return to normal


screen knowledge_display():
    frame:
        xpos 10 ypos 10
        padding (10, 5)
        background "#000000AA"  # Semi-transparent black box

        text "KP: [KP]" id "kp_text" color "#FFD700" size 70

label start:

    play music bgmusic

    show screen knowledge_display  # Show KP display at the start of the game

    show elek at left with fade:
        linear 1.0 alpha 0.5

    'Elek Budny, A new member of the Metal Orchestra, was enrolled in Computer Science. 
    "Well, coding is fun", he initially thought. Yet that idea would constantly be challenged when he is to sit in front of the computer, reading documentations
    and figuring out how to code.'
    'He needed inspirations... Something that is up close and personal.'

    show elek at left:
        linear 1.0 alpha 1

    gdansk '"To jest złe, Where to even start? — No wait."'
    gdansk '"Of course! SADOVNITSA!"'

    show elek at left:
        linear 1.0 alpha 0.5
    "Something up close and personal... Yes, Elek can just walk up to Sadovnitsa, asking her to give him a little ride through different universes. So why wouldn't he just take
    up the chance and..."
    "Look up the history of Programming Language, so that he could figure out how to do his future projects?"

    call first_computation
    call father_of_computer
    call first_programmer
    call birth_of_modern

    call end_game
    #to end
    return 

    call today_landscape

    scene black
    with fade

    pause 1.0  

    show text "To Be Continued..." with dissolve

    pause 2.0  

    return  # Go back to the main menu


label transition_chap1:

    scene black with dissolve
    show text "Ancient Times\n300-500 BCE" with Pause(1.5)
    scene black with dissolve

    return

label transition_chap2:

    scene black with dissolve
    show text "Early 19th\nCentury" with Pause(1.5)
    scene black with dissolve

    return

label transition_chap3:

    scene black with dissolve
    show text "Mid 19th\nCentury" with Pause(1.5)
    scene black with dissolve

    return

label transition_chap4:

    scene black with dissolve
    show text "Mid 20th\nCentury" with Pause(1.5)
    scene black with dissolve

    return

# credits
label end_game:
    scene black
    with fade

    "To be continuted..."
    "Thank you for playing!"
    
    
    return

label transition_chap5:

    scene black with dissolve
    show text "21st Century" with Pause(1.5)
    scene black with dissolve

    return

label transition_chap6:

    scene black with dissolve
    show text "2000s to Present\nWeb & Open Source Age" with Pause(1.5)
    scene black with dissolve

    return
