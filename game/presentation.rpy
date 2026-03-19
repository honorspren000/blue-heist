init python:
    def panel(image=None, xpos=0, ypos=0, width=640, height=360, fill="#0b1623",
              accent="#c7a56a", wash=None, label=None, caption=None,
              tilt=0.0, motion=None, frame="#020305"):
        return {
            "image": image,
            "xpos": xpos,
            "ypos": ypos,
            "width": width,
            "height": height,
            "fill": fill,
            "accent": accent,
            "wash": wash,
            "label": label,
            "caption": caption,
            "tilt": tilt,
            "motion": motion,
            "frame": frame,
        }


transform slow_breathe:
    zoom 1.0
    ease 4.5 zoom 1.02
    ease 4.5 zoom 1.0
    repeat


transform panel_settle:
    alpha 0.0
    zoom 0.98
    yoffset 24
    easeout 0.28 alpha 1.0 zoom 1.0 yoffset 0


transform panel_slide_left:
    alpha 0.0
    xoffset -140
    easeout 0.30 alpha 1.0 xoffset 0


transform panel_slide_right:
    alpha 0.0
    xoffset 140
    easeout 0.30 alpha 1.0 xoffset 0


transform bubble_pop:
    alpha 0.0
    zoom 0.76
    yoffset 24
    easeout 0.16 alpha 1.0 zoom 1.04 yoffset 0
    easein 0.08 zoom 1.0


transform bubble_snap:
    alpha 0.0
    zoom 0.88
    xoffset 22
    easeout 0.14 alpha 1.0 zoom 1.0 xoffset 0


transform sfx_burst:
    alpha 0.0
    zoom 1.45
    easeout 0.10 alpha 1.0 zoom 0.94
    easein 0.08 zoom 1.0


transform sfx_rattle:
    alpha 0.0
    zoom 1.22
    easeout 0.12 alpha 1.0 zoom 1.0
    linear 0.05 xoffset -14
    linear 0.05 xoffset 12
    linear 0.05 xoffset -8
    linear 0.04 xoffset 0


transform sfx_swipe:
    alpha 0.0
    xoffset -120
    easeout 0.16 alpha 1.0 xoffset 0


style window:
    background None
    left_padding 58
    right_padding 72
    top_padding 24
    bottom_padding 34


style namebox:
    xpos 72
    ypos 46
    xpadding 22
    ypadding 10
    background Solid("#c7a56a")


style say_label:
    font gui.name_text_font
    size 24
    bold True
    color "#08111b"
    xalign 0.0
    yalign 0.5


style say_dialogue:
    font gui.text_font
    size 38
    color "#f4efe6"
    xpos 82
    ypos 96
    xsize 1260
    adjust_spacing False
    line_spacing 7
    outlines [(2, "#08101a55", 0, 0)]


style say_narration is say_dialogue:
    color "#f2ecdf"
    ypos 82
    xsize 1288
    line_spacing 10


style say_thought is say_dialogue:
    color "#a7c5db"
    italic True


style choice_vbox:
    xalign 0.5
    ypos 308
    yanchor 0.5
    spacing 18


style choice_button:
    xminimum 1280
    xpadding 52
    ypadding 22
    background Solid("#0d1a28ee")
    hover_background Solid("#14314aee")
    selected_background Solid("#1c4261ee")
    insensitive_background Solid("#0d1a2866")


style choice_button_text:
    font gui.interface_text_font
    size 32
    color "#f4efe6"
    hover_color "#c7a56a"
    selected_color "#8ed2ff"
    textalign 0.0


style quick_menu:
    xalign 1.0
    yalign 0.0
    xoffset -32
    yoffset 28
    spacing 16
    xpadding 20
    ypadding 14
    background Solid("#04070dc0")


style quick_button:
    background None
    hover_background Solid("#16304977")
    xpadding 8
    ypadding 4


style quick_button_text:
    font gui.interface_text_font
    size 22
    color "#c6d2dd"
    hover_color "#8ed2ff"


style main_menu_frame:
    xsize 520
    background Solid("#04070dd8")


style game_menu_outer_frame:
    background Solid("#04070dd8")


style navigation_button:
    xpadding 16
    ypadding 10
    background None
    hover_background Solid("#16304955")


style navigation_button_text:
    font gui.interface_text_font
    size 31


style comic_panel_label is default:
    font gui.interface_text_font
    size 22
    bold True
    color "#f4efe6"
    outlines [(2, "#07111b", 0, 0)]
    kerning 2


style comic_panel_caption_frame is empty


style comic_panel_caption_frame:
    background Solid("#04070de0")
    left_padding 18
    right_padding 18
    top_padding 10
    bottom_padding 10


style comic_panel_caption is default:
    font gui.text_font
    size 24
    color "#f4efe6"
    outlines [(2, "#07111b", 0, 0)]


style impact_bubble_name is default:
    font gui.interface_text_font
    size 22
    bold True
    color "#08111b"
    xalign 0.5
    textalign 0.5


style impact_bubble_text is default:
    font gui.name_text_font
    size 38
    bold True
    color "#08111b"
    xalign 0.5
    textalign 0.5
    layout "subtitle"


screen comic_panels(panels):
    zorder 30

    for panel_data in panels:
        use comic_panel(panel_data)


screen comic_panel(panel_data):
    $ panel_width = panel_data.get("width", 640)
    $ panel_height = panel_data.get("height", 360)
    $ inner_width = panel_width - 40
    $ inner_height = panel_height - 44
    $ caption_y = panel_height - 82
    $ tilt_transform = Transform(rotate=panel_data.get("tilt", 0.0))

    fixed:
        xpos panel_data.get("xpos", 0)
        ypos panel_data.get("ypos", 0)
        xsize panel_width
        ysize panel_height
        at panel_data.get("motion", panel_settle), tilt_transform

        add Solid("#00000066") xpos 14 ypos 14 xsize panel_width ysize panel_height
        add Solid(panel_data.get("frame", "#020305"))
        add Solid(panel_data.get("accent", "#c7a56a")) xpos 12 ypos 12 xsize (panel_width - 24) ysize 10

        frame:
            background Solid(panel_data.get("fill", "#0b1623"))
            xpos 20
            ypos 24
            xsize inner_width
            ysize inner_height
            left_padding 0
            right_padding 0
            top_padding 0
            bottom_padding 0

            if panel_data.get("image") is not None:
                add panel_data["image"] xsize inner_width ysize inner_height

            if panel_data.get("wash") is not None:
                add Solid(panel_data["wash"]) xsize inner_width ysize inner_height

        if panel_data.get("label"):
            text panel_data["label"] style "comic_panel_label" xpos 36 ypos 32

        if panel_data.get("caption"):
            frame:
                style "comic_panel_caption_frame"
                xpos 28
                ypos caption_y

                text panel_data["caption"] style "comic_panel_caption"


screen comic_bubble(message, xpos, ypos, tail="bottom_left", width=420, who=None,
                    motion=bubble_pop, xanchor=0.5, yanchor=0.5):
    zorder 50

    $ props = bubble.properties.get(tail, bubble.properties["bottom_left"])
    $ top_pad = props.get("window_top_padding", 22)
    $ bottom_pad = props.get("window_bottom_padding", 24)

    window:
        xpos xpos
        ypos ypos
        xanchor xanchor
        yanchor yanchor
        xsize width
        background props["window_background"]
        top_padding top_pad
        bottom_padding bottom_pad
        left_padding 34
        right_padding 34
        at motion

        vbox:
            xfill True
            spacing 4

            if who is not None:
                text who style "impact_bubble_name"

            text message style "impact_bubble_text"


screen impact_word(message, xpos, ypos, color="#f4efe6", accent="#8ed2ff",
                   size=120, rotation=-6, motion=sfx_burst,
                   xanchor=0.5, yanchor=0.5):
    zorder 55
    $ tilt_transform = Transform(rotate=rotation)

    text message:
        xpos xpos
        ypos ypos
        xanchor xanchor
        yanchor yanchor
        color color
        size size
        font gui.name_text_font
        bold True
        kerning 3
        outlines [(12, "#06111cf0", 0, 0), (4, accent, 0, 0)]
        at motion, tilt_transform
