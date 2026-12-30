# Additive visual interface for Love & Sex: Second Base 26.8.0d.
# All positions and interaction directives come from the installed version.
default persistent.lssb_map_places = "standard"
default persistent.lssb_map_camera = "whole"

init 1000 python:
    _lssb_visual_ui_variant = "lssb_visual_ui_26_8_0d"
    _lssb_visual_ui_ru_labels = {'Home': 'Дом', 'Mall': 'Торговый центр', 'Street': 'Улица', 'Club': 'Клуб', 'Gym': 'Спортзал', 'Waterpark': 'Аквапарк', 'City': 'Город', 'Office': 'Офис', 'Aquarium': 'Океанариум', 'University': 'Университет', 'Park': 'Парк', 'Dark alley': 'Тёмный переулок', 'Car workshop': 'Автомастерская', 'Beach': 'Пляж', 'Cemetery': 'Кладбище', 'Church': 'Церковь', 'Movie theater': 'Кинотеатр', 'Forest': 'Лес', 'Gym reception': 'Вход в спортзал', 'Hospital': 'Больница', 'Karting track': 'Картодром', 'Maid Cafe': 'Мейд-кафе', 'Mansion': 'Особняк', 'Night Club': 'Ночной клуб', 'Photo Studio': 'Фотостудия', 'Police Station': 'Полиция', 'Pub': 'Паб', 'Rooftop': 'Крыша', 'Sex shop': 'Секс-шоп', 'Strip club': 'Стрип-клуб', 'Recording Studio': 'Студия звукозаписи', 'Trailer Park': 'Трейлерный парк', 'Uptown': 'Верхний город', 'Front Porch': 'Крыльцо', 'Reading room': 'Библиотека', 'Living Room': 'Гостиная', 'Hallway': 'Коридор', 'Bathroom': 'Ванная', 'Kitchen': 'Кухня', 'Pool': 'Бассейн', 'Attic': 'Чердак', 'My Bedroom': 'Моя спальня', "Sasha's Bedroom": 'Спальня Саши', "Minami's Bedroom": 'Спальня Минами', "[bree.name]'s Bedroom": 'Спальня [bree.name]', "Audrey's home": 'Дом Одри', "Palla's home": 'Дом Паллы', 'First\nFloor': 'Первый\nэтаж', 'Second\nFloor': 'Второй\nэтаж', 'Amusement park': 'Парк аттракционов', 'Amusement Park': 'Парк аттракционов', 'Amusement': 'Парк аттракционов', "Amy's home": 'Дом Эми', "Amy's Home": 'Дом Эми', 'Amyhome': 'Дом Эми', 'Golf course': 'Поле для гольфа', 'Golf Course': 'Поле для гольфа', 'Golf': 'Гольф', "Kat's home": 'Дом Кэт', "Kat's Home": 'Дом Кэт', 'Kathome': 'Дом Кэт', 'Restaurant': 'Ресторан', 'Shooting range': 'Тир', 'Shooting Range': 'Тир', 'Shootingrange': 'Тир', "Victor's safehouse": 'Убежище Виктора', "Victor's Safehouse": 'Убежище Виктора', 'Victorsafehouse': 'Убежище Виктора', 'Zoo': 'Зоопарк', 'Bedroom4': 'Спальня 4', 'Bedroom6': 'Спальня 6', "Mike's Bedroom": 'Спальня Майка', "Mike's bedroom": 'Спальня Майка'}
    _lssb_visual_ui_label_offsets = {
        "sexshop": (-6, False),
        "alley": (-12, False),
        "photostudio": (14, False),
        "trailer": (-42, False),
        "beach": (0, True),
    }
    # The bigger city of 26.11.1: captions that would touch a neighbour with the whole city on screen,
    # moved sideways. Searched so that nothing overlaps at any zoom.
    _lssb_visual_ui_city_label_offsets = {"alley": 2, "audreylivingroom": 26, "garage": 4, "kart": 12,
        "policestation": -16, "rooftop": -4, "victorsafehouse": -20}

    # How big the places of the city map are drawn (Settings, persistent.lssb_map_places). The game's own
    # size covers the city; "tiny" is chosen by the player, any other value means the standard size.
    _lssb_visual_map_sizes = {
        "standard": dict(hex="map_hex_small", icon=.8, text=12, padding=(4, 1), width=120, gap=14, shift=.75),
        "tiny": dict(hex="map_hex_tiny", icon=.65, text=10, padding=(3, 1), width=100, gap=11, shift=.62),
    }

    # The place under the mouse. A screen variable of the map does not reach the screens it uses.
    class _LssbVisualMapState(NoRollback):
        hovered = None

    _lssb_visual_map_state = _LssbVisualMapState()

    # The phone, the tracker or a load can take the map away from under the mouse: no "unhovered" then.
    def _lssb_visual_map_forget_hover():
        if _lssb_visual_map_state.hovered is not None and (not renpy.get_screen("map")
                or renpy.get_screen("smartphone") or renpy.get_screen("story_tracker")):
            _lssb_visual_map_state.hovered = None
        # 26.12.0: a click between the places zooms in, and the game keeps that zoom. With "the whole city" chosen
        # the next visit to the map starts from the whole city again.
        if (_lssb_visual_map_can_fit and persistent.lssb_map_camera != "game" and not renpy.get_screen("map")
                and ScrollingMap._target_width != ScrollingMap.MIN_SIZE[0]):
            _lssb_visual_map_camera()

    config.interact_callbacks.append(_lssb_visual_map_forget_hover)

    # The game opens the city bigger than the screen, and it slides after the mouse. "whole" lets the camera
    # back away until the city fits: nothing left to scroll until the player zooms in with the wheel.
    _lssb_visual_map_native_size = getattr(getattr(store, "ScrollingMap", None), "MIN_SIZE", None)
    _lssb_visual_map_can_fit = (isinstance(_lssb_visual_map_native_size, tuple) and hasattr(ScrollingMap, "reset")
        and getattr(ScrollingMap, "ART_SIZE", None) == (2880, 1620)
        and ("map_locations", "lssb_visual_ui_26_8_0d") in renpy.display.screen.screens)

    def _lssb_visual_map_camera(mode=None):
        if mode is not None:
            persistent.lssb_map_camera = mode
        if _lssb_visual_map_can_fit:
            whole = persistent.lssb_map_camera != "game"
            size = (config.screen_width, config.screen_height) if whole else _lssb_visual_map_native_size
            ScrollingMap.MIN_SIZE = size
            ScrollingMap.reset()
            # 26.12.0: reset() keeps the zoom and the place it had, so the opening view is set here.
            ScrollingMap._target_width = float(size[0])
            ScrollingMap._set_width(size[0])
            ScrollingMap._scroll = None

    if _lssb_visual_map_can_fit:
        _lssb_visual_map_camera()
        # The game's own lint measures the distances for its own opening view.
        config.lint_hooks.insert(0, lambda: setattr(ScrollingMap, "MIN_SIZE", _lssb_visual_map_native_size))

    def _lssb_visual_map_size():
        return _lssb_visual_map_sizes["tiny" if persistent.lssb_map_places == "tiny" else "standard"]

    def _lssb_visual_ui_translate(value):
        translated = renpy.translation.translate_string(value)
        # The achievement also uses "Beach"; its title is not a place caption.
        if (renpy.game.preferences.language == "russian" and value == "Beach"
                and translated == "Любовь к пляжу"):
            return "Пляж"
        if translated == value and renpy.game.preferences.language == "russian":
            return _lssb_visual_ui_ru_labels.get(value, value)
        return translated

    # The name may hold "[bree.name]", which the native "!t" prints literally.
    def _lssb_visual_go_to(name):
        return renpy.translation.translate_string("Go to [helper_name!t]").replace("[helper_name!t]", _lssb_visual_ui_translate(name))

    # Top bar tooltips of 26.11.0. The game prints them as they are (substitute False),
    # so the bar builds them translated. "Date" alone is another word in the game's strings.
    _lssb_visual_hud_ru = {
        "Smartphone": "Телефон", "Story tracker": "Отслеживание сюжета",
        "Time and date": "Время и дата", "Season: ": "Время года: ",
        "Alarm clock": "Будильник", "Wakes you at {}:00.": "Разбудит тебя в {}:00.",
        "Sick": "Болезнь", "Days left before you feel better.": "Сколько дней осталось до выздоровления.",
        "Injured": "Травма", "Days left before you heal.": "Сколько дней осталось до заживления.",
        "Money": "Деньги",
        "How close the band is to its next step up.": "Насколько группа близка к следующей ступени.",
        "Date": "Свидание", "How well the date is going.": "Насколько удачно проходит свидание.",
        "Rehearsal": "Репетиция", "How far the band practice has got.": "Насколько продвинулась репетиция группы.",
        "Chores": "Домашние дела", "How much of the housework is done.": "Какая часть работы по дому сделана.",
        "Investigation": "Расследование", "How far the investigation has got.": "Насколько продвинулось расследование.",
        "Career": "Карьера", "Your progress toward the next promotion.": "Твой прогресс до следующего повышения.",
        "No promotion left in this job.": "На этой работе повышений больше нет.",
        "Energy": "Энергия", "Grooming": "Ухоженность", "Hunger": "Голод", "Fun": "Веселье",
        "Fitness": "Фитнес", "Knowledge": "Знания", "Charm": "Обаяние",
        "Activities tire you out; sleep restores it.": "Занятия отнимают силы; сон их восстанавливает.",
        "Wears off through the day; a shower restores it.": "Падает в течение дня; восстанавливается в душе.",
        "Wears off through the day; eating restores it.": "Падает в течение дня; восстанавливается едой.",
        "Wears off through the day; fun activities restore it.": "Падает в течение дня; восстанавливается развлечениями.",
        "Raised by training and swimming. Opens physical choices and wins sporty challenges.":
            "Растёт от тренировок и плавания. Открывает силовые варианты и помогает побеждать в спортивных состязаниях.",
        "Raised by studying. Opens clever choices and some stories.":
            "Растут от учёбы. Открывают умные варианты и некоторые истории.",
        "Raised by tanning, the hot tub, parties and stylish clothes. Helps you flirt, make a move and date.":
            "Растёт от загара, джакузи, вечеринок и стильной одежды. Помогает флиртовать, делать первый шаг и ходить на свидания.",
    }
    _lssb_visual_hud_seasons = {"spring": "весна", "summer": "лето", "fall": "осень", "autumn": "осень", "winter": "зима"}

    def _lssb_visual_hud(value):
        if renpy.game.preferences.language == "russian" and value in _lssb_visual_hud_ru:
            return _lssb_visual_hud_ru[value]
        return renpy.translation.translate_string(value)

    def _lssb_visual_hud_season(name):
        if renpy.game.preferences.language == "russian":
            return _lssb_visual_hud_seasons.get(str(name).lower(), _lssb_visual_ui_translate(str(name)))
        return name

    # Native hud_stat_line(): a need's or attribute's name and what it is about.
    def _lssb_visual_hud_stat_line(stat):
        details = HUD_STAT_DETAILS.get(stat.name)
        line = "{b}" + _lssb_visual_hud(stat.name) + "{/b}"
        return line + ("\n{size=-3}" + _lssb_visual_hud(details) + "{/size}" if details else "")

    class _LssbVisualLabelBackground(renpy.Displayable):
        # Render a single SVG at the final caption dimensions. Slicing an SVG
        # Frame produces independently pixel-aligned pieces on the GL renderer.
        def __init__(self, fill="#104968", **properties):
            super(_LssbVisualLabelBackground, self).__init__(**properties)
            self.fill = fill

        def render(self, width, height, st, at):
            width, height = max(1, int(width)), max(1, int(height))
            key = (width, height)
            if getattr(self, "_panel_size", None) != key:
                svg = ('<svg xmlns="http://www.w3.org/2000/svg" '
                       'width="%d" height="%d" viewBox="0 0 %d %d">'
                       '<rect x=".5" y=".5" width="%d" height="%d" rx="5.5" '
                       'fill="%s" fill-opacity=".94" stroke="#a7e3f6" '
                       'stroke-opacity=".82"/></svg>') % (
                           width * 4, height * 4, width, height, width - 1, height - 1, self.fill)
                self._panel_image = renpy.display.im.Data(
                    svg.encode("utf-8"), "lssb_label.svg", oversample=4)
                self._panel_size = key
            return renpy.render(self._panel_image, width, height, st, at)

    # Vector stand-ins for the small native capsules, bubbles and avatar discs, which turn
    # into visible steps when a 1280x720 interface is scaled to a large window.
    # Colours and border widths are sampled from the native PNGs.
    def _lssb_visual_shape_svg(kind, w, h):
        capsule = '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" %s/>'
        def pill(inset_x, inset_y, attrs):
            width, height = w - 2 * inset_x, h - 2 * inset_y
            return capsule % (inset_x, inset_y, width, height, min(height, width) / 2.0, attrs)
        defs = ('<defs><linearGradient id="v" x2="0" y2="1"><stop stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>'
            '<linearGradient id="h"><stop stop-color="#000" stop-opacity=".07"/><stop offset="1" stop-color="#fff" stop-opacity=".07"/></linearGradient></defs>')
        if kind in ("choice_idle", "menu_idle"):
            # The native choice box keeps a 45px transparent margin at each end.
            inset = 46.5 if kind == "choice_idle" and w > 200 else 3.5
            body = (defs % ("#70c2e9", "#5caed6") + pill(inset, 3.5, 'fill="url(#v)" stroke="#00688c" stroke-width="3"')
                + pill(inset, 3.5, 'fill="url(#h)"'))
        elif kind in ("choice_hover", "menu_hover"):
            body = (defs % ("#e97d96", "#d65d7a") + pill(1.0, 1.0, 'fill="none" stroke="#f99fb3" stroke-opacity=".7" stroke-width="2"')
                + pill(3.5, 3.5, 'fill="url(#v)" stroke="#ead2d7" stroke-width="3"') + pill(3.5, 3.5, 'fill="url(#h)"'))
        elif kind in ("button_idle", "button_hover"):
            fill = ("#4eaad7", "#4aa2cd") if kind == "button_idle" else ("#2e79b6", "#2a72ab")
            body = (defs % fill + '<rect x="1.5" y="1.5" width="%.1f" height="%.1f" rx="13" fill="url(#v)" fill-opacity=".85" stroke="#00688c" stroke-width="3"/>' % (w - 3, h - 3))
        elif kind == "panel":
            # The status bar. As a Frame it is cut into nine pieces, and the map shows between them in some windows.
            body = ('<defs><linearGradient id="p" x2="0" y2="1"><stop stop-color="#348db4" stop-opacity=".96"/><stop offset="1" stop-color="#186b91" stop-opacity=".96"/></linearGradient></defs>'
                '<rect x="1.25" y="1.25" width="%.1f" height="%.1f" rx="13" fill="url(#p)" stroke="#064f6c" stroke-width="2.5"/>'
                '<rect x="3.25" y="3.25" width="%.1f" height="%.1f" rx="11" fill="none" stroke="#bdeeff" stroke-opacity=".38" stroke-width="1"/>') % (w - 2.5, h - 2.5, w - 6.5, h - 6.5)
        elif kind in ("bubble_send", "bubble_received"):
            colour = "#2890b4" if kind == "bubble_send" else "#00688c"
            body = '<rect width="%d" height="%d" rx="12" fill="%s"/>' % (w, h, colour)
        elif kind in ("disc_send", "disc_received"):
            colour = "#2890b4" if kind == "disc_send" else "#00688c"
            body = '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (w / 2.0, h / 2.0, min(w, h) / 2.0 - .5, colour)
        else:
            # Ring over an avatar: covers the stepped edge of the portrait underneath.
            colour = "#2890b4" if kind == "ring_send" else "#00688c"
            body = '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="%s" stroke-width="3"/>' % (w / 2.0, h / 2.0, min(w, h) / 2.0 - 1.5, colour)
        return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">%s</svg>'
            % (w * 4, h * 4, w, h, body))

    class _LssbVisualShape(renpy.Displayable):
        # One SVG rendered at the exact size the layout gives it, like the map captions.
        def __init__(self, kind, **properties):
            super(_LssbVisualShape, self).__init__(**properties)
            self.kind = kind

        def render(self, width, height, st, at):
            width, height = max(2, int(width)), max(2, int(height))
            images = _lssb_visual_shape_cache.setdefault(self.kind, {})
            if (width, height) not in images:
                if len(images) > 64:
                    images.clear()
                images[(width, height)] = renpy.display.im.Data(
                    _lssb_visual_shape_svg(self.kind, width, height).encode("utf-8"), "lssb_shape.svg", oversample=4)
            return renpy.render(images[(width, height)], width, height, st, at)

    _lssb_visual_shape_cache = {}

    if True and _lssb_visual_ui_variant not in config.variants:
        config.variants.insert(0, _lssb_visual_ui_variant)

style lssb_visual_ui_frame is overlay_ui_frame:
    background _LssbVisualShape("panel")

style lssb_visual_map_label is text:
    font "exo2_bold"
    size 15
    color "#ffffff"
    outlines []
    text_align 0.5
    line_spacing -1
    layout "greedy"

screen _lssb_visual_map_label(label, x, y, location_id=None):
    # Only the caption is bounded; the location button and character icons retain
    # their exact original coordinates, geometry and hit area.
    $ label_dx, label_below = _lssb_visual_ui_label_offsets.get(location_id, (0, False))
    $ label_x = x + label_dx
    $ label_width = max(36, min(150, int(2 * min(label_x, config.screen_width - label_x)) - 12))
    frame:
        background _LssbVisualLabelBackground()
        padding (6, 2)
        xpos label_x
        ypos (y + 24 if label_below else y - 22)
        xanchor 0.5
        yanchor (0.0 if label_below else 1.0)
        xmaximum label_width
        # This font sits low in its line box; 1 px centres the Russian capitals.
        text _lssb_visual_ui_translate(label) style "lssb_visual_map_label" xmaximum (label_width - 12) yoffset (-1 if renpy.game.preferences.language == "russian" else 0) alt ""

# One place of the city map: the marker, who is there, the caption. (x, y) is the marker's centre.
# In the scrolling city of 26.11.1 the place is its own 1x1 box and (x, y) is (0, 0); `edge` is None there.
screen _lssb_visual_map_place(location, x, y, label_dx=0, label_below=False, edge=None):
    $ hovered = _lssb_visual_map_state.hovered == location.id
    $ size = _lssb_visual_map_size()
    $ everyone = location.get_present_npcs_ids_by_tag()
    $ npcs = everyone[:6]
    $ self_voicing_location = f"{location.display_name}; {'; '.join(everyone)}"
    # Every hover redraws the whole map: only when it has something to show.
    $ follow = len(everyone) > 6
    $ go_there = [Function(setattr, _lssb_visual_map_state, "hovered", None), Function(location.travel_to), SetVariable("game.room", location.id), Return()]
    imagebutton auto "lssb_visual_quality/ui/" + size["hex"] + "_%s.svg" xpos x ypos y xanchor 0.5 yanchor 0.5 alt self_voicing_location:
        action go_there
        hovered (SetField(_lssb_visual_map_state, "hovered", location.id) if follow else None)
        unhovered (SetField(_lssb_visual_map_state, "hovered", None) if follow else None)
    for n_index, npc in enumerate(npcs):
        $ x_g = y_g = 0
        if n_index == 1:
            $ y_g = 35
        elif n_index:
            $ x_g = 29 if n_index in [2, 4] else -29
            $ y_g = 19 if n_index in [2, 3] else -19
        fixed:
            xpos x + int(round(x_g * size["icon"]))
            ypos y + int(round(y_g * size["icon"]))
            xsize 25
            ysize 25
            xanchor 0.5
            yanchor 0.5
            at Transform(zoom=size["icon"])
            add "gui/icons/icon_bg_small.png"
            add f"notify {npc}"
    use map_more_people(x, y, len(everyone), hovered)
    if location.id == "housemap":
        $ location_name = "Home"
    elif location.id == "mallmap":
        $ location_name = "Mall"
    elif location.id == "street":
        $ location_name = "Street"
    elif location.id == "nightclub":
        $ location_name = "Club"
    elif location.id == "gymreception":
        $ location_name = "Gym"
    elif location.id == "waterpark":
        $ location_name = "Waterpark"
    else:
        $ location_name = location.display_name
    $ label_x = x + (label_dx if edge is None else int(label_dx * size["shift"]))
    $ label_width = size["width"] if edge is None else max(36, min(size["width"], int(2 * min(label_x, edge - label_x)) - 12))
    # The caption needs a box of its own to lay the words out; a click on it goes there as well.
    fixed:
        xysize (label_width, 60)
        xpos label_x
        ypos (y + size["gap"] + 2 if label_below else y - size["gap"])
        xanchor 0.5
        yanchor (0.0 if label_below else 1.0)
        button:
            style "empty"
            background _LssbVisualLabelBackground()
            hover_background _LssbVisualLabelBackground("#2f7fa3")
            padding size["padding"]
            xalign 0.5
            yalign (0.0 if label_below else 1.0)
            keyboard_focus False
            action go_there
            alt ""
            # This font sits low in its line box; 1 px centres the Russian capitals.
            text _lssb_visual_ui_translate(location_name) style "lssb_visual_map_label" size size["text"] xmaximum (label_width - 2 * size["padding"][0]) yoffset (-1 if renpy.game.preferences.language == "russian" else 0) alt ""

# Game 26.11.1: the game's own `map` screen scrolls and zooms the city; this copy draws the places on it.
screen map_locations(locations):
    variant "lssb_visual_ui_26_8_0d"
    for location in locations:
        fixed:
            xysize (1, 1)
            at map_location_place(location.id)
            use _lssb_visual_map_place(location, 0, 0, _lssb_visual_ui_city_label_offsets.get(location.id, 0))

screen housemap(locations):
    variant "lssb_visual_ui_26_8_0d"
    default hovered_location = None
    if not (renpy.get_screen("smartphone") or renpy.get_screen("story_tracker")):
        fixed:
            at master_bleed
            if house_floor != 0:
                add "bg housemap first"
                imagebutton auto "gui/down_%s.png" action SetVariable("house_floor",0) xpos 250 ypos 530 xanchor 0.5 yanchor 0.5 alt "go to home first floor"
                text _lssb_visual_ui_translate("First\nFloor") font "exo2_bold" outlines [(1, "#083449")] color "#ffffff" xpos 250 ypos 610 xanchor 0.5 yanchor 0.5 alt ""
            else:
                imagebutton auto "gui/up_%s.png" action SetVariable("house_floor",1) xpos 250 ypos 530 xanchor 0.5 yanchor 0.5 alt "go to home second floor"
                text _lssb_visual_ui_translate("Second\nFloor") font "exo2_bold" outlines [(1, "#083449")] color "#ffffff" xpos 250 ypos 610 xanchor 0.5 yanchor 0.5 alt ""
            imagebutton auto "gui/map/city_%s.png" action SetVariable("game.room", "map"), Return() xpos 1000 ypos 530 xanchor 0.5 yanchor 0.5 alt "go to city"
            text _lssb_visual_ui_translate("City") font "exo2_bold" outlines [(1, "#083449")] color "#ffffff" xpos 1000 ypos 610 xanchor 0.5 yanchor 0.5 alt ""
            for location in [l for l in locations if l.id in housemap_location_positions[house_floor]]:
                $ x, y = housemap_location_positions[house_floor][location.id]
                $ everyone = location.get_present_npcs_ids()
                $ npcs = everyone[:6]
                $ self_voicing_location = f"{location.display_name}; {'; '.join(everyone)}"
                imagebutton auto "lssb_visual_quality/ui/map_hex_%s.svg" xpos x ypos y xanchor 0.5 yanchor 0.5 alt self_voicing_location:
                    action SetVariable("game.room",location.id), Return()
                    hovered SetScreenVariable("hovered_location", location.id)
                    unhovered SetScreenVariable("hovered_location", None)
                for n_index, npc in enumerate(npcs):
                    $ x_g = x
                    $ y_g = y
                    if n_index == 1:
                        $ y_g += 35
                    elif n_index:
                        if n_index in [2, 4]:
                            $ x_g += 29
                        else:
                            $ x_g = x - 29
                        if n_index in [2, 3]:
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
                        add f"notify {npc}"
                use map_more_people(x, y, len(everyone), hovered_location == location.id)
                $ location_name = location.display_name
                use _lssb_visual_map_label(location_name, x, y, location.id)
        if persistent.new_ui:
            use actions([(a, a.icon, a.display_name) for a in Activity.valid_activities()])
            use tooltip

screen overlay_ui():

    variant "lssb_visual_ui_26_8_0d"

    default helper = False

    if helper:

        $ helper_name, helper_type = helper

    zorder 1

    use button_screen

    default self_voicing_date = f"{game.calendar.hour_of_day}:00\n{game.calendar.day_of_week_name} {game.calendar.day_of_season} {game.calendar.season_name}"

    if not HIDE_UI:

        if persistent.notifications == True and NOTIFICATIONS and game.room not in ["map", "housemap", "mallmap"]:

            $ display_notifications()

        hbox xalign 0.5 ypos 10 spacing 10:

            frame:

                xysize (80, 80)

                style "invisible_frame"

                has imagebutton auto "lssb_visual_quality/ui/smart_%s.svg"

                align (0.5, 0.5)
                tooltip HudTooltip(_lssb_visual_hud("Smartphone"))

                if renpy.get_screen(["room", "smartphone", "map", "housemap", "mallmap"]):

                    action ToggleScreen("smartphone")

                else:

                    sensitive False

                alt "smartphone"

            hbox spacing 10:

                python:

                    is_sick = game.flags.sick

                    is_injured = game.flags.injured

                vbox:

                    xsize 218

                    spacing 5

                    box_justify True

                    vbox:

                        spacing 0
                        fixed xysize (218, 47):

                            frame:

                                xfill True

                                ysize 47

                                padding (14, 9)

                                if game.calendar.is_day:

                                    background "lssb_visual_quality/ui/date_day.svg"

                                else:

                                    background "lssb_visual_quality/ui/date_night.svg"

                                python:

                                    hour = f"{game.calendar.hour_of_day}:00"

                                    day = game.calendar.day_of_week_short_name.capitalize()

                                    date = str(game.calendar.day_of_season)

                                    icon = f"gui/icons/icon_{game.calendar.season_name}.png"

                                hbox:

                                    align (1.0, 0.5)

                                    spacing 5

                                    style_prefix "ui"

                                    text hour alt ""

                                    text day alt ""

                                    text date alt ""

                                    add icon

                            button:

                                style "empty"
                                xysize (218, 47)

                                action NullAction()

                                keyboard_focus False

                                alt self_voicing_date
                                tooltip HudPanel(218, ["{b}" + _lssb_visual_hud("Time and date") + "{/b}\n{size=-3}" + _lssb_visual_hud("Season: ") + _lssb_visual_hud_season(game.calendar.season_name) + "{/size}"])

                        if game.flags.alarm_clock and game.room == "bedroom1":

                            frame:

                                xfill True

                                ysize 40

                                yoffset -5

                                padding (19, 10)

                                background "gui/alarm_box.png"

                                hbox spacing 10 align (0.5, 0.5):

                                    add "gui/icons/icon_hour.png" yalign 0.5

                                    text "[game.flags.alarm_time]:00" alt "" size 22 color "#006284"

                                button:

                                    style "empty"

                                    action NullAction()

                                    keyboard_focus False
                                    alt "Alarm at [game.flags.alarm_time]:00"
                                    tooltip HudTooltip(_lssb_visual_hud("Alarm clock"), _lssb_visual_hud("Wakes you at {}:00.").format(game.flags.alarm_time))

                    if not renpy.get_screen(["smartphone", "story_tracker", "smartphone_choice", "inventory", "shopping"]):

                        if is_sick:

                            textbutton "[game.timers.sick] ['day' if game.timers.sick == 1 else 'days']":

                                text_style "ui_text"

                                text_xalign 0.5

                                xfill True

                                padding (0, 0)

                                background "gui/physicalstates_icons/physicalstate_sickness.png"

                                sensitive None

                                action NullAction()

                                keyboard_focus False

                                alt "Sickness for [game.timers.sick] day"
                                tooltip HudTooltip(_lssb_visual_hud("Sick"), _lssb_visual_hud("Days left before you feel better."))

                        if is_injured:

                            textbutton "[game.timers.injured] ['day' if game.timers.injured == 1 else 'days']":

                                text_style "ui_text"

                                text_xalign 0.5

                                xfill True

                                padding (0, 0)

                                background "gui/physicalstates_icons/physicalstate_bleed.png"

                                sensitive None

                                action NullAction()

                                keyboard_focus False

                                alt "Injured for [game.timers.injured] day"
                                tooltip HudTooltip(_lssb_visual_hud("Injured"), _lssb_visual_hud("Days left before you heal."))

                        use keep_at_it_status

                if game.room != "map" or persistent.new_ui:

                    $ needs = sorted(hero.get_needs(), key=lambda x: x.name)

                    frame xysize (297, 47) style "lssb_visual_ui_frame":

                        has hbox align (0.5, 0.5) spacing 5
                        for need_index, need in enumerate(needs):

                            frame xysize (64, 40):

                                style "empty"

                                yalign 0.5

                                hbox spacing 3:

                                    yalign 0.5

                                    fixed xysize (32, 32):

                                        add need.icon align (0.5, 0.5)

                                    if need < 1:

                                        label str(need) alt "" xsize 30 text_style "ui_text_error"

                                    elif need < 3:

                                        label str(need) alt "" xsize 30 text_style "ui_text_warning"

                                    else:

                                        label str(need) alt "" xsize 30 text_style "ui_text"

                                button:

                                    style "empty"
                                    xysize (64, 40)

                                    action NullAction()

                                    keyboard_focus False

                                    alt need.name + str(need)

                                    tooltip hud_bar_panel(297, len(needs), need_index, 64, 5, _lssb_visual_hud_stat_line(need))

                    $ attrs = [a for a in sorted(hero.get_attributes(), key=lambda x: x.name) if a.name != "Morality"]

                    frame xysize (297, 47) style "lssb_visual_ui_frame":

                        has hbox align (0.5, 0.5) spacing 9
                        for attr_index, attr in enumerate(attrs):

                            frame xysize (77, 40):

                                style "empty"

                                yalign 0.5

                                fixed xysize (32, 32):

                                    yalign 0.5

                                    xpos 0

                                    add attr.get_icon() align (0.5, 0.5)

                                if attr.is_at_maximum_cap:

                                    text "{size=*1.5}∞{/size}" alt "" xpos 39 yalign 0.5 style "ui_text"

                                else:

                                    text str(attr.val) alt "" xpos 39 yalign 0.5 style "ui_text"

                                button:

                                    style "empty"
                                    xysize (77, 40)

                                    action NullAction()

                                    keyboard_focus False

                                    alt attr.name + str(attr)
                                    tooltip hud_bar_panel(297, len(attrs), attr_index, 77, 9, _lssb_visual_hud_stat_line(attr))

                    fixed xysize (150, 90):

                        frame xysize (150, 47) style "lssb_visual_ui_frame":

                            add hero.money.icon yalign 0.5

                            $ money = str(hero.money)
                            $ full_money = "{:,}".format(hero.money.val)

                            label money alt "" align (1.0, 0.5) text_style "ui_text"

                        button:

                            style "empty"
                            xysize (150, 47)

                            action NullAction()

                            keyboard_focus False
                            alt "money " + full_money
                            tooltip HudPanel(150, ["{b}" + _lssb_visual_hud("Money") + "{/b}" + ("" if money == str(hero.money.val) else "\n{size=-3}" + full_money + "{/size}")])

                        if (

                            game.active_date or
                            (game.room in ["studio"] and (game.flags.bandpractice or game.flags.band_reputation)) or

                            (Room.has_tag(game.room, 'home') and game.flags.chores < 100 and not game.flags.cleaningservices) or

                            (Room.has_tag(game.room, 'work') and (game.flags.worksatisfaction or game.flags.underinvestigation)) or

                            (game.room == 'bedroom1' and game.flags.alarm_clock)

                            ) and IN_EVENT_WITH != "tuto":
                            vbox align (1.0, 1.0) spacing 2:
                                if game.room in ["studio"] and game.flags.band_reputation:
                                    yoffset 39

                                default self_voicing_progressbar = ""
                                default progress_tooltip = None
                                if game.room in ["studio"] and game.flags.band_reputation:
                                    fixed xysize (218, 31):
                                        $ band_pct = Band.tier_progress()
                                        $ band_tier_voicing = BandTier.current().display + ": " + str(band_pct) + "%"
                                        $ self_voicing_progressbar = band_tier_voicing + ". "
                                        use percentile(band_pct, "gui/icons/icon_star_big.png")
                                        button:
                                            style "empty"
                                            action NullAction()
                                            keyboard_focus False
                                            alt band_tier_voicing
                                            tooltip HudTooltip(_lssb_visual_hud(BandTier.current().display), _lssb_visual_hud("How close the band is to its next step up."))
                                fixed xysize (218, 31):

                                    if game.active_date:

                                        $ self_voicing_progressbar = "date: " + str(game.active_date.score) + "%"
                                        $ progress_tooltip = HudTooltip(_lssb_visual_hud("Date"), _lssb_visual_hud("How well the date is going."))

                                        use percentile(game.active_date.score, "gui/icons/icon_dating.png", lower_bound=-100)

                                    elif game.room in ["studio"] and game.flags.bandpractice:
                                        $ self_voicing_progressbar += "rehearsal: " + str(game.flags.bandpractice) + "%"
                                        $ progress_tooltip = HudTooltip(_lssb_visual_hud("Rehearsal"), _lssb_visual_hud("How far the band practice has got."))

                                        use percentile(game.flags.bandpractice, "gui/icons/icon_guitar.png")

                                    elif Room.has_tag(game.room, 'home') and game.flags.chores < 100 and not game.flags.cleaningservices:

                                        $ self_voicing_progressbar = "chores: " + str(game.flags.chores) + "%"
                                        $ progress_tooltip = HudTooltip(_lssb_visual_hud("Chores"), _lssb_visual_hud("How much of the housework is done."))

                                        use percentile(game.flags.chores, "gui/icons/icon_chores.png")

                                    elif Room.has_tag(game.room, 'work') and game.flags.underinvestigation:

                                        $ self_voicing_progressbar = "investigation" + str(game.flags.workinvestigation) + "%"
                                        $ progress_tooltip = HudTooltip(_lssb_visual_hud("Investigation"), _lssb_visual_hud("How far the investigation has got."))

                                        use percentile(game.flags.workinvestigation, "gui/icons/icon_investigation.png")

                                    elif Room.has_tag(game.room, 'hospital') and game.flags.angelainvestigation and not game.flags.angela_test_results:

                                        $ self_voicing_progressbar = "investigation" + str(game.flags.angelainvestigation) + "%"
                                        $ progress_tooltip = HudTooltip(_lssb_visual_hud("Investigation"), _lssb_visual_hud("How far the investigation has got."))

                                        use percentile(game.flags.angelainvestigation, "gui/icons/icon_investigation.png")

                                    elif Room.has_tag(game.room, 'work') and game.flags.worksatisfaction and not game.flags.capped_promotion:

                                        $ val = game.flags.worksatisfaction if not game.flags.promoted else game.flags.worksatisfaction * 100 // game.get_promotion_cost()

                                        $ self_voicing_progressbar = "career: " + str(val) + "%"
                                        $ progress_tooltip = HudTooltip(_lssb_visual_hud("Career"), _lssb_visual_hud("Your progress toward the next promotion."))

                                        use percentile(val, "gui/icons/icon_career.png")

                                    elif Room.has_tag(game.room, 'work') and game.flags.capped_promotion:

                                        bar value StaticValue(100/100.) style "overlay_ui_bar"

                                        hbox spacing 10 xalign 0.5:

                                            add "gui/icons/icon_career.png" yalign 0.5

                                            text "Max" alt "" yalign 0.5 style "ui_text"

                                        $ self_voicing_progressbar = "career: " + "Max"
                                        $ progress_tooltip = HudTooltip(_lssb_visual_hud("Career"), _lssb_visual_hud("No promotion left in this job."))

                                    button:

                                        style "empty"

                                        action NullAction()

                                        keyboard_focus False

                                        alt self_voicing_progressbar
                                        tooltip progress_tooltip

                else:

                    frame:

                        style "invisible_frame"

                        xysize (536, 47)

                        if not IN_EVENT_WITH and not IN_ACTIVITY_WITH:

                            $ valid_activities = [(valid_activity, valid_activity.icon, valid_activity.display_name) for valid_activity in Activity.valid_activities()]
                            $ action_objects = [action_object for action_object, _icon, _name in valid_activities]

                            frame:

                                background Frame("gui/actions_box.png", Borders(10, 10, 10, 10)) xalign 0.5

                                xysize (450, 70)

                            hbox:

                                xalign 0.5

                                ypos 40

                                vbox:

                                    hbox spacing 5:
                                        for i, (action_object, action_icon, action_display_name) in enumerate(valid_activities):

                                            fixed:

                                                fit_first True

                                                imagebutton:

                                                    auto f"button_{action_icon} %s"

                                                    focus_mask True

                                                    hovered SetScreenVariable("helper", (action_display_name, "activity"))

                                                    unhovered SetScreenVariable("helper", False)

                                                    action [SetScreenVariable("helper", False), Return(action_object)]

                                                    tooltip action_object

                                                    alt action_display_name

                                                use keep_at_it_button(action_object)
                                                if renpy.variant("pc") and persistent.keyboard_shortcuts_display:
                                                    use key_hint(KeyboardShortcuts.action_hint(action_objects, i))

                    frame:

                        style "invisible_frame"

                        xysize (218, 47)

                frame:

                    xysize (80, 80)

                    style "invisible_frame"

                    imagebutton auto "lssb_visual_quality/ui/story_%s.svg":

                        align (0.5, 0.5)
                        tooltip HudTooltip(_lssb_visual_hud("Story tracker"))

                        if renpy.get_screen(["room", "story_tracker", "map", "housemap", "mallmap"]):

                            action ToggleScreen("story_tracker")

                        else:

                            sensitive False

                        alt "story tracker"

                    if IN_EVENT_WITH:

                        text "❗" align (0.5, 0.5) size 30 color "#96AEBE" outlines [(2, "#fff", 0, 0) ] alt ""

                        $ path_icon = "gui/action_icons/button_" + IN_EVENT_WITH + ".png"

                        if renpy.exists(path_icon):

                            add "gui/phone/ico_phone_insensitive.png" align (0.5, 0.5)

                            add path_icon align (0.5, 0.5)

        if not persistent.new_ui:

            use tooltip_old_ui

# Crisp menu and choice capsules. The game re-applies its deferred styles on each language
# change after the callbacks, so the same styles are repeated in translate blocks.
init 1004:
    style choice_button:
        background _LssbVisualShape("choice_idle")
        hover_background _LssbVisualShape("choice_hover")
    style main_menu_button:
        background _LssbVisualShape("menu_idle")
        hover_background _LssbVisualShape("menu_hover")
        insensitive_background Transform(_LssbVisualShape("menu_idle"), matrixcolor=SaturationMatrix(0))
    style custom_button:
        background _LssbVisualShape("button_idle")
        hover_background _LssbVisualShape("button_hover")

translate None style choice_button:
    background _LssbVisualShape("choice_idle")
    hover_background _LssbVisualShape("choice_hover")

translate None style main_menu_button:
    background _LssbVisualShape("menu_idle")
    hover_background _LssbVisualShape("menu_hover")
    insensitive_background Transform(_LssbVisualShape("menu_idle"), matrixcolor=SaturationMatrix(0))

translate None style custom_button:
    background _LssbVisualShape("button_idle")
    hover_background _LssbVisualShape("button_hover")

translate russian style choice_button:
    background _LssbVisualShape("choice_idle")
    hover_background _LssbVisualShape("choice_hover")

translate russian style main_menu_button:
    background _LssbVisualShape("menu_idle")
    hover_background _LssbVisualShape("menu_hover")
    insensitive_background Transform(_LssbVisualShape("menu_idle"), matrixcolor=SaturationMatrix(0))

translate russian style custom_button:
    background _LssbVisualShape("button_idle")
    hover_background _LssbVisualShape("button_hover")

