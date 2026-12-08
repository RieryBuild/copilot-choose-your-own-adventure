def choose(prompt, options):
    while True:
        answer = input(f"{prompt} ({'/'.join(options)}): ").strip().lower()
        if answer in options:
            return answer
        print("Please choose one of:", ", ".join(options))


print("You wake beneath towering trees in a mysterious forest.")
has_lantern = False
scene = "forest"

while True:
    if scene == "forest":
        choice = choose("Where will you go?", ["north", "east"])
        if choice == "north":
            scene = "crossroads"
        else:
            print("You wander into a sucking bog and disappear beneath the mud.")
            print("ENDING: Lost forever.")
            break

    elif scene == "crossroads":
        choice = choose("A sign points toward camp, river, or cave.", ["camp", "river", "cave"])
        if choice == "camp":
            scene = "camp"
        elif choice == "river":
            scene = "river"
        elif has_lantern:
            scene = "cave"
        else:
            print("The cave is pitch-black. You need a lantern to enter.")
            scene = "crossroads"

    elif scene == "camp":
        print("At an abandoned campsite, you spot a lantern.")
        choice = choose("Take it or leave it?", ["take", "leave"])
        if choice == "take":
            has_lantern = True
            print("You take the lantern.")
        scene = "crossroads"

    elif scene == "river":
        print("A cold river cuts across your path.")
        choice = choose("Cross the stepping stones or return?", ["cross", "return"])
        scene = "ridge" if choice == "cross" else "crossroads"

    elif scene == "cave":
        print("Your lantern reveals a narrow passage and a deep tunnel.")
        choice = choose("Which way?", ["passage", "tunnel"])
        if choice == "passage":
            scene = "ridge"
        else:
            print("The tunnel collapses behind you. You cannot find your way out.")
            print("ENDING: Lost in the dark.")
            break

    elif scene == "ridge":
        print("From a ridge, you see smoke rising beyond the trees.")
        choice = choose("Follow the trail home or descend into the forest?", ["trail", "descend"])
        if choice == "trail":
            print("You follow the trail and reach your welcoming home.")
            print("ENDING: You made it home!")
            break
        scene = "forest"
