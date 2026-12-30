# Readable interaction card. Information visibility and stat calculations stay native.
init 1009 python:
    _lssb_npc_variant = "lssb_npc_card_26_8_0d"
    _lssb_npc_measure_cache = {}

    def _lssb_npc_label(key):
        if _preferences.language == "russian":
            return {"Name:": "Имя:", "Status:": "Статус:", "Age:": "Возраст:",
                "Birthday:": "День рождения:", "Birth control:": "Контрацепция:",
                "Fertility:": "Фертильность:", "Sex count:": "Интимных контактов:",
                "Babies:": "Дети:", "Job:": "Работа:", "Traits": "Черты"}[key]
        return renpy.translation.translate_string(key)

    def _lssb_npc_text_height(value, width, bold=False):
        key = (value, width, bold)
        if key not in _lssb_npc_measure_cache:
            if len(_lssb_npc_measure_cache) >= 256:
                _lssb_npc_measure_cache.clear()
            probe = Text(value, substitute=False, font="exo2_bold" if bold else "exo2_regular",
                size=16, line_spacing=2, xsize=width, layout="tex")
            _lssb_npc_measure_cache[key] = int(renpy.render(probe, width, 720, 0., 0.).get_size()[1])
        return _lssb_npc_measure_cache[key]

    def _lssb_npc_information(girl):
        header = [("name", "Name:", _lssb_person_name(str(girl.name)))]
        if girl.status:
            header.append(("status", "Status:", _lssb_phone_status(girl)))
        header.append(("age", "Age:", str(girl.age + girl.flags.age_increase)))
        fields = []
        if girl.flags.birthdayknown:
            fields.append(("birthday", "Birthday:", _lssb_phone_birthday(girl)))
        if girl.is_female:
            if (girl.sub >= 75 or girl.love >= 75) and girl.sexperience > 1:
                fields.append(("contraception", "Birth control:",
                    _lssb_inventory_text("Yes" if girl.flags.pill else "No")))
            if hero.has_skill("fertility_assessment"):
                fields.append(("fertility", "Fertility:", ("Беременна" if _preferences.language == "russian" else _lssb_inventory_text("Pregnant"))
                    if girl.is_visibly_pregnant or girl.flags.toldpreg else str(min(int(girl.fertility * hero.fertility_modifier), 100) if hero.is_male else girl.fertility) + "%"))
        if girl.sexperience >= 1:
            fields.append(("sex_count", "Sex count:", str(girl.sexperience)))
        if girl.flags.mikeBabies or girl.flags.otherBabies:
            fields.append(("babies", "Babies:", str(girl.flags.mikeBabies + girl.flags.otherBabies)))
        job = girl.flags.job
        if job:
            fields.append(("job", "Job:", _lssb_inventory_text(JOBS[job].name)))
        fields = [(key, _lssb_npc_label(label), value) for key, label, value in fields]
        # 26.11.0: body data and the desire of the day, as the native card lists them.
        for row in girl.measurements.wide_lines():
            for body_name, body_value in row:
                fields.append(("body_" + body_name.lower().replace(" ", "_"), _lssb_card_text(body_name) + ":", _lssb_card_value(body_value)))
        craving = Craving.of(girl)
        if craving:
            fields.append(("desire", _lssb_card_text("Desire") + " (" + _lssb_card_text(Craving.kind_label(craving)) + "):",
                _lssb_card_desire(Craving.display_name(girl)) + (" {font=DejaVuSans.ttf}✔{/font}" if craving["done"] else "")))
        # Let the font layout wrap complete words, rather than inserting breaks
        # from the number of characters in the untranslated strings.
        # A trait not found out yet shows as "???" (26.11.0).
        traits = ", ".join([_lssb_inventory_text(t.replace("_", " ").capitalize()) for t in sorted(girl.traits.known)]
            + ["​???"] * sum(1 for t in girl.traits if t not in girl.traits.known))
        header = [(key, "{b}" + _lssb_npc_label(label) + "{/b} " + value) for key, label, value in header]
        fields = [(key, label, value,
            max(22, _lssb_npc_text_height(label, 208, True),
                _lssb_npc_text_height(value, 154))) for key, label, value in fields]
        header_height = max(106, sum(_lssb_npc_text_height(value, 278) for key, value in header) + 4*(len(header)-1))
        content_height = header_height
        if fields:
            content_height += 10 + sum(row[3] for row in fields) + 4*(len(fields)-1)
        if traits:
            content_height += 10 + _lssb_npc_text_height(_lssb_npc_label("Traits"), 376, True) + 4 + _lssb_npc_text_height(traits, 376)
        attributes = [attr.for_ui(girl) for attr in girl.get_attributes() if attr.visible()]
        # 26.11.0 took the date score off the card: the top bar shows it.
        budget = (520 if persistent.new_ui else 430) - 36*len(attributes)
        panel_height = min(content_height + 28, max(140, budget))
        alt = ". ".join([value for key, value in header] + [label + " " + value for key, label, value, height in fields])
        if traits:
            alt += ". " + _lssb_npc_label("Traits") + ": " + traits
        return header, fields, traits, header_height, panel_height, attributes, alt

    # 26.12.0: the card's second page, what the person likes and dislikes. Two columns as in the game:
    # [[(title, [(line, weight, text width, row height)])], ...] and the height of the page.
    def _lssb_npc_likes(girl):
        found = girl.factor_profile()
        left = [s for k in ("shared", "dates") for s in DesireFactors.sections if s[0] == k]
        right = [s for s in DesireFactors.sections if s[0] not in ("shared", "dates")]
        columns, tallest = [], 0
        for sections in (left, right):
            column, height = [], 0
            for key, title in sections:
                if not found.get(key):
                    continue
                rows = []
                title = _lssb_card_text(title)
                height += _lssb_npc_text_height(title, 180, True) + 10
                for line, weight in found[key]:
                    line, width = _lssb_card_text(line), 180 - 17 * abs(weight)
                    rows.append((line, weight, width, max(20, _lssb_npc_text_height(line, width))))
                    height += rows[-1][3] + 2
                column.append((title, rows))
            columns.append(column)
            tallest = max(tallest, height)
        return columns, tallest

    def _lssb_npc_page_alt(girl, details):
        name = _lssb_person_name(str(girl.name))
        if _preferences.language == "russian":
            return ("Назад к карточке: " if details else "Подробнее: ") + name
        return ("Back to {}'s sheet" if details else "Details about {}").format(name)

    # 26.11.0 shows a stat bar's tooltip in a panel that prints its text as it is.
    def _lssb_npc_bar_tooltip(text):
        if not text:
            return text
        if hasattr(store, "_lssb_stat_tooltip"):
            return _lssb_stat_tooltip(text) or _lssb_inventory_text(text)
        return _lssb_inventory_text(text)

    # The Purity note was reworded in 26.11.0; the 26.10.0 table keeps the old wording too.
    if hasattr(store, "_lssb_stat_texts"):
        _lssb_stat_texts.setdefault("How innocent {name} still is. Sets {name}'s outfits and slows {name}'s frustration.",
            "Насколько {name} ещё невинна. Определяет её одежду и замедляет рост неудовлетворённости.")

    def _lssb_npc_activate():
        _lssb_npc_measure_cache.clear()
        if True:
            if _lssb_npc_variant in config.variants:
                config.variants.remove(_lssb_npc_variant)
            config.variants.insert(0, _lssb_npc_variant)

    for _lssb_npc_language in set(renpy.known_languages()) | {None, "russian"}:
        config.language_callbacks[_lssb_npc_language].append(_lssb_npc_activate)
    _lssb_npc_activate()

style lssb_npc_text is default:
    font "exo2_regular"
    size 16
    line_spacing 2
    layout "tex"
    outlines []

screen npc_info(girl, clear=False):
    variant "lssb_npc_card_26_8_0d"
    default npc_info_page = "sheet"
    $ header, fields, traits, header_height, panel_height, attributes, info_alt = _lssb_npc_information(girl)
    $ details = npc_info_page == "details"
    if details:
        $ likes_columns, likes_height = _lssb_npc_likes(girl)
        $ panel_height = min(likes_height + 34 + 28, max(140, (520 if persistent.new_ui else 430) - 36*len(attributes)))
    $ text_color = "#ffffff" if clear else gui.text_color
    $ chibi_path = f"gui/id_chibi/{girl.id}.png"
    $ chibi_box = (npc_info_chibi_boxes.get(chibi_path) or npc_info_chibi_boxes.setdefault(chibi_path, tuple(renpy.load_surface(chibi_path).get_bounding_rect()))) if renpy.loadable(chibi_path) else None
    vbox:
        id "lssb_npc_card"
        if persistent.new_ui:
            at npc_info
        else:
            at npc_info_old_ui
        ypos (90 if persistent.new_ui else 80)
        xsize 420
        spacing 6
        frame:
            id "lssb_npc_panel"
            xysize (420, panel_height)
            padding (0, 0)
            background _LssbInventoryPanel(opacity=".95")
            viewport:
                id "lssb_npc_scroll"
                pos (16, 14)
                xysize (376, panel_height - 28)
                mousewheel True
                draggable True
                arrowkeys True
                pagekeys True
                button:
                    style "empty"
                    action ToggleLocalVariable("npc_info_page", true_value="details", false_value="sheet")
                    keyboard_focus False
                    alt (_lssb_npc_page_alt(girl, details) + ". " + info_alt)
                    xsize 376
                    if details:
                        vbox:
                            id "lssb_npc_details"
                            xsize 376
                            fixed:
                                xysize (376, 34)
                                text ("{b}" + _lssb_person_name(str(girl.name)) + "{/b}") id "lssb_npc_details_name" style "lssb_npc_text" xsize 340 color text_color substitute False alt ""
                                text "◀" style "filter_title_select_text" size 18 align (1.0, 0.0) alt ""
                            hbox:
                                spacing 16
                                for likes_index, likes_column in enumerate(likes_columns):
                                    vbox:
                                        id ("lssb_npc_likes_" + str(likes_index))
                                        xsize 180
                                        spacing 2
                                        for likes_title, likes_rows in likes_column:
                                            text likes_title style "lssb_npc_text" font "exo2_bold" xsize 180 color text_color substitute False alt ""
                                            for likes_line, likes_weight, likes_width, likes_row in likes_rows:
                                                hbox:
                                                    ysize likes_row
                                                    spacing 3
                                                    text likes_line style "lssb_npc_text" xmaximum likes_width color text_color substitute False alt ""
                                                    for likes_i in range(abs(likes_weight)):
                                                        add Transform("gui/character_sheet/character_sheet_{}.png".format("O" if likes_weight > 0 else "X"), xysize=(14, 14)) yoffset 3
                                            null height 4
                    else:
                        vbox:
                            id "lssb_npc_content"
                            xsize 376
                            fixed:
                                id "lssb_npc_header"
                                xysize (376, header_height)
                                text "🔍" style "filter_title_select_text" size 18 align (1.0, 0.0) alt ""
                                if chibi_box:
                                    add Transform(chibi_path, crop=chibi_box, fit="contain", xysize=(84,106))
                                vbox:
                                    xpos 98
                                    xsize 278
                                    spacing 4
                                    for key, value in header:
                                        text value id ("lssb_npc_" + key) style "lssb_npc_text" xsize 278 color text_color substitute False alt ""
                            if fields:
                                null height 10
                                vbox:
                                    id "lssb_npc_fields"
                                    xsize 376
                                    spacing 4
                                    for key, label, value, row_height in fields:
                                        fixed:
                                            id ("lssb_npc_row_" + key)
                                            xysize (376, row_height)
                                            text label id ("lssb_npc_label_" + key) style "lssb_npc_text" font "exo2_bold" xsize 208 color text_color substitute False alt ""
                                            text value id ("lssb_npc_value_" + key) style "lssb_npc_text" xpos 222 xsize 154 color text_color substitute False alt ""
                            if traits:
                                null height 10
                                vbox:
                                    id "lssb_npc_traits_block"
                                    xsize 376
                                    spacing 4
                                    text _lssb_npc_label("Traits") style "lssb_npc_text" font "exo2_bold" xsize 376 color text_color substitute False alt ""
                                    text traits id "lssb_npc_traits" style "lssb_npc_text" xsize 376 color text_color substitute False alt ""
            vbar:
                id "lssb_npc_scrollbar"
                value YScrollValue("lssb_npc_scroll")
                pos (401, 14)
                xysize (5, panel_height - 28)
                unscrollable "hide"
                base_bar Solid("#176984")
                thumb Solid("#c2f0ff")
                thumb_offset 0
        for index, attr_bar_ui in enumerate(attributes):
            fixed:
                id ("lssb_npc_stat_" + str(index))
                xysize (420, 30)
                bar:
                    id ("lssb_npc_vbar_" + str(index))
                    xysize (420, 30)
                    value attr_bar_ui['vbar']['value']
                    range attr_bar_ui['vbar']['range']
                    left_bar _lssb_phone_bar_image("full", 420, 30)
                    right_bar _lssb_phone_bar_image("empty", 420, 30)
                bar:
                    id ("lssb_npc_lbar_" + str(index))
                    xysize (420, 30)
                    value attr_bar_ui['lbar']['value']
                    range attr_bar_ui['lbar']['range']
                    left_bar _lssb_phone_bar_image(attr_bar_ui['lbar']['left'], 420, 30)
                    right_bar _lssb_phone_bar_image(attr_bar_ui['lbar']['right'], 420, 30)
                add attr_bar_ui['icon'] align (0.25, 0.5)
                text attr_bar_ui['text'] align (0.5, 0.5) size 23 color "#ffffff" font "exo2_regular" alt ""
                if attr_bar_ui.get('chevrons'):
                    text attr_bar_ui['chevrons'] align (0.72, 0.5) yoffset -3 size 28 color "#ffffff" outlines [(2, "#11707e", 0, 0)] font "exo2_regular" alt ""
                if attr_bar_ui['lock']:
                    add "gui/icons/icon_lock.png" align (0.87, 0.5)
                button:
                    style "empty"
                    xysize (420, 30)
                    action NullAction()
                    keyboard_focus False
                    tooltip npc_bar_panel(_lssb_npc_bar_tooltip(attr_bar_ui.get("tooltip")), len(attributes), index, 420)
                    alt replace_tags_alt(f"{attr_bar_ui['icon']} {attr_bar_ui['text']} {' is Lock' if attr_bar_ui['lock'] else ''}")
