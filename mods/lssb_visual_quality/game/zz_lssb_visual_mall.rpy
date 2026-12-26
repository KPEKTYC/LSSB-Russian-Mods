# Mall map extension. All gameplay actions remain those of the native screen.
init 1004 python:
    if renpy.has_image("mallmap", exact=True):
        _lssb_visual_ui_ru_labels.update({'Mall Southside': 'Южное крыло', 'Mall Northside': 'Северное крыло', 'Arcade': 'Игровые автоматы', 'Electronic Store': 'Электроника', 'Coffee Shop': 'Кофейня', 'Jewelry Store': 'Ювелирный магазин', 'Clothes Shop': 'Магазин одежды', 'Drug Store': 'Аптека', 'Bakery': 'Пекарня', 'Book Store': 'Книжный магазин', 'Flower Shop': 'Цветочный магазин', 'Tattoo Shop': 'Тату-салон', 'Tattoo Parlor': 'Тату-салон', 'Tattooshop': 'Тату-салон'})
        # Replace the leaf image. The native layeredimage and its name are retained.
        lssb_hd.replace_image("mallmap", Image("lssb_visual_quality/maps/mallmap.webp", oversample=4, mipmap=True))

screen mallmap(locations):
    variant "lssb_visual_ui_26_8_0d"
    default hovered_location = None
    if not (renpy.get_screen("smartphone") or renpy.get_screen("story_tracker")):
        fixed:
            at master_bleed
            add "bg mallmap"
            imagebutton auto "gui/map/city_%s.png" action SetVariable("game.room", "map"), Return() xpos 1100 ypos 600 xanchor 0.5 yanchor 0.5 alt _lssb_visual_ui_translate("City")
            text _lssb_visual_ui_translate("City") font "exo2_bold" size 26 outlines [(1, "#083449")] color "#ffffff" xpos 1100 ypos 680 xanchor 0.5 yanchor 0.5 alt ""
            for location in [l for l in locations if l.id in mallmap_location_positions]:
                $ x, y = mallmap_location_positions[location.id]
                $ girls = location.get_present_girls_ids()
                $ self_voicing_location = f"{_lssb_visual_ui_translate(location.display_name)}; {'; '.join(girls)}"
                imagebutton auto "lssb_visual_quality/ui/map_hex_%s.svg" xpos x ypos y xanchor 0.5 yanchor 0.5 alt self_voicing_location:
                    action [SetVariable("game.room", location.id), Return()]
                    hovered SetScreenVariable("hovered_location", location.id)
                    unhovered SetScreenVariable("hovered_location", None)
                for index, g in enumerate(girls[:6]):
                    $ x_g = x
                    $ y_g = y
                    if index == 1:
                        $ y_g += 35
                    elif index:
                        if index in [2, 4]:
                            $ x_g += 29
                        else:
                            $ x_g = x - 29
                        if index in [2, 3]:
                            $ y_g += 19
                        else:
                            $ y_g = y - 19
                    fixed:
                        xpos x_g
                        ypos y_g
                        xsize 25
                        ysize 25
                        xanchor 0.5
                        yanchor 0.5
                        add "gui/icons/icon_bg_small.png"
                        add "notify " + g
                use map_more_people(x, y, len(girls), hovered_location == location.id)
                if location.id == "mall1":
                    $ location_name = "Mall Southside"
                elif location.id == "mall2":
                    $ location_name = "Mall Northside"
                else:
                    $ location_name = location.display_name
                use _lssb_visual_map_label(location_name, x, y, location.id)
