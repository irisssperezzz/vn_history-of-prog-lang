# The script of the game goes in this file.

# The game starts here.

init:
    image black = Solid((0, 0, 0, 255))

label start:

    play music bgmusic

    "There are historical figures that changed our lives..."

    "A profound frontier of rising technology..."

    "It is time to go on a journey..."

    "A journey to explore some historical figures that changed the 
    path for human evolution..."

    "And evolution of the Programming Languages and Computing."

    call first_computation
    call father_of_computer
    call first_programmer
    call birth_of_modern
    call today_landscape

    return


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

label transition_chap5:

    scene black with dissolve
    show text "21st Century" with Pause(1.5)
    scene black with dissolve

    return
