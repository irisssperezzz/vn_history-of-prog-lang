# History for the Abacus 

image analytical_eng = Transform("chapter2/analytical_engine.png", zoom=2.0)
image jac_loom = Transform("chapter2/jacquardloom.png", zoom=2.0)

image blueprint = Transform("chapter2/charlesblueprint.png", zoom=0.8)

image c_bab = Transform("chapter2/charlesbabbage.png")
image jac = Transform("chapter2/josephmariejacquard.png")

label father_of_computer:

    call transition_chap2

    scene analytical_eng

    show c_bab

    babbage "Imagine a machine that can compute without error."

    babbage "A device that will forever change science and industry."

    call question2

    scene jac_loom

    show jac
    
    jacq "These punched cards guide my loom to weave intricate patterns."
    
    jacq "Who would have thought they could inspire machines beyond weaving?"

    call question3

    return

label question2:

    # babbage
    menu:
        babbage "Guess what device I am making?"

        "Cooking Engine":
            babbage "That is not the correct answer.\nAgain."
            jump question2
        "Analytical Engine":
            babbage "That's correct!"
            babbage "With the abacus, we can calculate the secrets of the universe more swiftly than ever before."
            babbage "Now it's time for you to move forward to your journey."
        "Cabbage Engine":
            babbage "Close enough.\nTry again my student."
            jump question2
    return

label question3:

    # joseph jacquard
    menu:
        jacq "Can you guess what device is behind me?"

        "Jacquard Loom":
            jacq "That's correct!\nI'm glad it is named after me."
            jacq "Now it's time for you to move forward to your journey."
        "Clothings Loom":
            jacq "That is not the correct answer.\nAgain."
            jump question3
        "Punching Loom":
            jacq "Close enough.\nTry again my student."
            jump question3
    return