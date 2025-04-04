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

    "perhaps, the tear through time has become apparent, where the past and the present is where Elek travels."

    "Inside the Bletchley Park lies a room where a machine lied lifeless, barely a ray of beam shone through. But when the sun began to set..."

    "Elek would be stunned by a blinding light emitted from the entire building, teleporting him to the past."
    scene white
    with Dissolve(0.2) 
    scene enigma with fade

    show turing with dissolve

    "Before him was the same machine that broke the vital encryption in order to end the war."
    "A machine that is calibrated to break the code of the enemies of the Great Britain..."

    code_breaker "Can machines think? Perhaps not, but they can certainly compute."

    code_breaker "The question is, how far can we push this capability?"

    code_breaker "Before this machine's potential is to be realized, breaking the Wehrmacht's code?..."

    #elek enters
    show elek:
        xpos -0.3 ypos 0.125 # Start off-screen left
        ease 2 xpos 0 alpha 1.0 

    gdansk "Greetings."
    "Having a militaristic background in the Metal Orchestra and his country of origin, Elek would give Turing a two-finger salute to the code breaker."

    code_breaker "Ah, I heard that there were reinforcements from the commonwealth, yes? Were there any new sets of codes?"

    hide elek
    show elek_think at left
    with dissolve

    gdansk "Unfortunately, there were none. Though, regarding the machine..."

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
    scene black with fade

    scene bg_hopper

    show hopper

    grace_hop "Hello there, sailor! I’m Grace Hopper."

    grace_hop "Ever wonder why you don’t need to write in 1s and 0s anymore? You can thank me and the compiler."

    call question7

    return

label question5:

    # turing
    menu:
        code_breaker "Yes? The machine behind me?"

        "The machine that breaks the enigma code?":
            gdansk "Is that the machine that is going to break the enigma code?"
            code_breaker "Indeed it is! This code breaker will change the course of war!"
            code_breaker "Yet here lies the greatest challenges for all of us: Through this sea of seemingly random code and ever-changing code sequence..."
            code_breaker "How can we tell what symbols corresponds with what alphabets in a set time?"
            call ponder
        "Giant film machine?":
            gdansk "...does that document every aerial recon images?"
            code_breaker "It is not, my fellow airman."
            code_breaker "It is a machine created and molded by my colleagues... An electric brain that attempted to decode that ciphered radio you may receive when you flew across enemy skies."
            code_breaker "Now, if you may excuse me..."
            gdansk "..."
            "seeing how busy the man looked through the sea of papers and his machines, Elek felt sorry to further bother him and moved on..."
    return

label ponder:

    menu:
        "Try to figure out patterns":
            "Elek looked around the place filled with sheets of ciphered strings..."
            "yet to no avail he could make sense out of it, so Elek would watch the man doing his job until dusk came..."
    
        "Solve issue with observation" if KP >= 1:
            "Elek looked around the place filled with sheets of ciphered strings..."
            "And to decode everything, one would have to seek patterns so that they could relate things."

            show elek_think:
                linear 0.1 alpha 1
                linear 0.05 yoffset 50  
                linear 0.05 yoffset 0    # Move up and down
            gdansk "hmm? Look at these papers... Each of them have this specific pattern at the end of the strings."
            scene black with fade
            "With the insights given, Elek and the man would further discuss on the details of the ciphered code, before Elek would leave and let his team further prove the concepts and change the
             outcome of war effort..."
            
            "At night, he would be teleported to another place the moment a bombing run was about to blow him up during his return to the city..."

    
        "Solve issue with observation (KP needed)" if KP < 1:
            "Elek doesn't have enough knowledge to figure everything out..."
            jump ponder
    return

label question6:

    # neumann
    menu:
        architect "Can you guess what it is?"

        "ALIAS machine":
            architect "Not the correct answer, my student.\nGuess again."
            jump question6
        "AIS machine":
            architect "Not an accurate answer."
            jump question6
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