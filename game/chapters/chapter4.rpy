image bg_turing = "chapter4/bletchley_park.png"
image turing = "chapter4/alan_turing.png"
image enigma = "chapter4/enigma_machine.png"
image bg_neumann = "chapter4/princeton_univ.png"
image neumann = "chapter4/john_von_neumann.png"
image ias = "chapter4/ias_machine.png"
image bg_hopper = "chapter4/univac_i.png"
image hopper = "chapter4/grace_hopper.png"

label birth_of_modern:

    call transition_chap4

### TURING ROUTE (linear)
    scene bg_turing

    "perhaps, the tear through time has become apparent, where "

    "Inside the Bletchley Park, we can visit a room where Alan Turing is working."

    "A machine that would break the vital encryption of ending the war."

    scene enigma with fade

    show turing with dissolve

    code_breaker "Can machines think? Perhaps not, but they can certainly compute."

    code_breaker "The question is, how far can we push this capability?"

    code_breaker "I think this machine is the key to breaking one's enemies code..."

    call question5

### NEUMANN ROUTE (linear)

    scene bg_neumann

    "At the Princeton University."
    "There is a professor and a member of the Institute for Advanced Study."

    hide bg_neumann

    show ias_machine

    show neumann

    architect "Hello there dear student, I will show you the machine that we already made for modern computing."

    call question6

### HOPPER ROUTE (linear)

    scene bg_hopper

    show hopper

    grace_hop "Hello there, sailor! I’m Grace Hopper."

    grace_hop "Ever wonder why you don’t need to write in 1s and 0s anymore? You can thank me and the compiler."

    call question7

    return

label question5:

    # turing
    menu:
        code_breaker "But, what machine am I using behind me?"

        "Turing Breaker":
            code_breaker "My colleague, it is not based on my name."
            code_breaker "But, I am the one who utilize it for breaking the code."
            jump question5
        "Enigma Machine":
            code_breaker "That is correct!"
            code_breaker "Now it is time for you to move forward."
        "Clocking-routing Machine":
            code_breaker "That is not the correct answer.\nAgain."
            jump question5
    return

label question6:

    # neumann
    menu:
        architect "Can you guess what it is?"

        "ALIAS machine":
            architect "Not the correct answer, my student.\nGuess again."
            jump question5
        "AIS machine":
            architect "Not an accurate answer."
            jump question5
        "IAS machine":
            architect "You got it!!"
            architect "Now, move forward to your next journey!"
    return

label question7:

    # hopper
    menu:
        grace_hop "What is my first invention and known to be the first compiler?"

        "COBOL":
            grace_hop "You got it!!"

            grace_hop "I wanted machines to speak the language of humans. ‘If then else’ is so much more friendly than binary."
            grace_hop "And I always carried nanoseconds in my pocket!"

            grace_hop "Now, move forward to your next journey!"
        "ALGO":
            agrace_hop "Not ALGO but you are almost there to guess the right answer."
            jump question5
        "BOHOL":
            grace_hop "Not the correct answer, my student.\nGuess again."
            jump question5

    return