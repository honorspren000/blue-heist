define n = Character(None, what_style="say_narration")
define m = Character("Margin", color="#f4efe6")
define p = Character("Pecks", color="#d8b57a")


label start:

    scene expression Solid("#08111b") at slow_breathe

    show screen comic_panels([
        panel(
            image=Solid("#102338"),
            xpos=82,
            ypos=86,
            width=860,
            height=470,
            accent="#8ed2ff",
            label="IRONMARK",
            caption="The Grand Vault. Most secure bank in the known world.",
            motion=panel_slide_left,
            tilt=-1.5,
        ),
        panel(
            image=Solid("#162435"),
            wash="#0f274480",
            xpos=1016,
            ypos=144,
            width=742,
            height=344,
            accent="#c7a56a",
            label="HEIST OF THE CENTURY",
            caption="847 boxes. No arrests. Nothing recovered.",
            motion=panel_slide_right,
            tilt=2.0,
        ),
    ]) as vault_panels

    n "Five years ago, The Grand Vault of Ironmark was robbed."
    n "The thieves made off with 847 safety deposit boxes and vanished so completely the story curdled into legend."
    n "Here's the thing: you were one of them."

    hide screen vault_panels

    show screen comic_panels([
        panel(
            image=Solid("#0e1c2d"),
            wash="#214c7260",
            xpos=94,
            ypos=104,
            width=760,
            height=404,
            accent="#c7a56a",
            label="THE BOX",
            caption="Oilcloth. Floorboard. Three months of not opening it.",
            motion=panel_slide_left,
            tilt=-2.0,
        ),
        panel(
            image=Solid("#1d2a3a"),
            wash="#c7a56a22",
            xpos=986,
            ypos=120,
            width=690,
            height=388,
            accent="#8ed2ff",
            label="KEY 7",
            caption="One brass key. One note: For when you're ready.",
            motion=panel_slide_right,
            tilt=1.0,
        ),
    ]) as apartment_panels

    n "When you finally pried your cut open, you found one brass key stamped with the number 7 and a note that read: For when you're ready."
    n "You were not, at nineteen, ready for any of this."

    show screen comic_bubble("They're opening the boxes.", xpos=1408, ypos=170, width=560, tail="bottom_left") as boxes_bubble
    n "Five years later, a letter arrived with an address in Ironmark, tomorrow's date, midnight, and that single underlined line."
    hide screen boxes_bubble

    show screen impact_word("KNOCK", xpos=1560, ypos=140, size=156, rotation=-8, motion=sfx_rattle) as knock_fx
    with hpunch
    n "The decision not to go lasted four hours, which was exactly how long it took for someone to knock on your door."
    hide screen knock_fx

    m "You decided, sensibly, that you were not going to Ironmark."
    hide screen apartment_panels

    show screen comic_panels([
        panel(
            image=Solid("#111b2a"),
            wash="#08111b40",
            xpos=120,
            ypos=88,
            width=760,
            height=468,
            accent="#8ed2ff",
            label="PECKS",
            caption="Exactly the same. Which was deeply rude of him.",
            motion=panel_slide_left,
            tilt=-1.5,
        ),
        panel(
            image=Solid("#1a2431"),
            wash="#c7a56a1c",
            xpos=1032,
            ypos=148,
            width=648,
            height=334,
            accent="#c7a56a",
            label="WANTED",
            caption="Questioning only. Reward: 400 marks.",
            motion=panel_slide_right,
            tilt=2.0,
        ),
    ]) as pecks_panels

    show screen comic_bubble("Margin.", xpos=270, ypos=214, width=280, tail="top_right", motion=bubble_snap) as margin_bubble
    p "Margin."
    hide screen margin_bubble

    m "No one calls me that anymore."
    p "I just did."

    show screen comic_bubble("Questioning only.", xpos=1384, ypos=242, width=404, tail="bottom_left") as wanted_bubble
    n "Pecks produced the wanted sketch with the optimism of a man trying to sell bad weather as a brisk breeze."
    hide screen wanted_bubble

    p "I thought it might be better if we traveled together."
    m "Given what circumstances?"
    p "The ones where Vorris is dead, Alandra is inconveniently arrested, and the other two have made choices I would characterize as ambitious."

    hide screen pecks_panels

    scene expression Solid("#101827") at slow_breathe

    show screen comic_panels([
        panel(
            image=Solid("#132033"),
            wash="#8ed2ff18",
            xpos=84,
            ypos=112,
            width=842,
            height=416,
            accent="#8ed2ff",
            label="IRONMARK EXPRESS",
            caption="A twelve-seat rattletrap pulled by horses offended by the road.",
            motion=panel_slide_left,
            tilt=-1.0,
        ),
        panel(
            image=Solid("#1a2431"),
            wash="#c7a56a20",
            xpos=1048,
            ypos=152,
            width=620,
            height=304,
            accent="#c7a56a",
            label="CALLOW",
            caption="Recovery specialist. Former thief. Patient problem.",
            motion=panel_slide_right,
            tilt=1.5,
        ),
    ]) as coach_panels

    show screen impact_word("RATTLE", xpos=1470, ypos=132, size=132, rotation=7, motion=sfx_rattle) as rattle_fx
    p "She doesn't need the box."
    m "What does she need?"

    show screen comic_bubble("The key.", xpos=1350, ypos=308, width=260, tail="bottom_left") as key_bubble
    p "The key."
    hide screen key_bubble

    hide screen rattle_fx

    n "The key in your coat pocket weighed nothing. It weighed everything."
    n "You had not spent five years hiding from the consequences of one bad night."
    n "You had spent five years walking slowly toward them."

    return
