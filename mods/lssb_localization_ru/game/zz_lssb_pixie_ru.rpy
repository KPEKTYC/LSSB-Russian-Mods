# Display-only translation; native game variables and branches stay unchanged.
init 1089 python in lssb_pixie:
    import renpy as engine
    import store
    _constant = True
    variant = 'lssb_pixie_ru'
    strings = {"Take Morgan's side": 'Поддержать Морган', "Takes Kleio's side": 'Поддержать Клео', "Don't pick a side": 'Не выбирать сторону', 'Choose Morgan': 'Выбрать Морган', 'Choose Kleio': 'Выбрать Клео', 'Cum inside': 'Кончить внутрь', 'Share the love': 'Поделиться любовью', 'Accept': 'Согласиться', 'Refuse': 'Отказаться', 'Fuck her pussy': 'Трахнуть её в киску', 'Fuck her ass': 'Трахнуть её в задницу', 'Give Morgan some attention': 'Уделить внимание Морган', 'Ask for a blowjob': 'Попросить минет', 'Give Kleio some attention': 'Уделить внимание Клео', 'Go on for the main course': 'Перейти к главному блюду', 'They keep going!': 'Они продолжают!', 'They listen': 'Они слушаются', 'Fuck Morgan': 'Трахнуть Морган', 'Fuck Kleio': 'Трахнуть Клео', 'Pull out': 'Вынуть член'}
    aliases = {'Поддержать Клео': 'Поддержать Клео', 'Выбрать Клео': 'Выбрать Клео', 'Уделить внимание Клео': 'Уделить внимание Клео', 'Трахнуть Клео': 'Трахнуть Клео', 'Вытащить': 'Вынуть член'}
    def caption(value):
        if engine.game.preferences.language != 'russian':return value
        node=engine.game.script.namemap.get(engine.game.context().current)
        filename=getattr(node,'filename','').replace('\\','/').split('/game/')[-1].removeprefix('game/')
        if filename=='ch/harems_full/pixie/events.rpy':
            return strings.get(value,aliases.get(value,engine.translation.translate_string(value,'russian')))
        return store.lssb_office_common.caption(value)
    def enter():
        if variant not in store.config.variants:store.config.variants.insert(0,variant)
    def leave():
        if variant in store.config.variants:store.config.variants.remove(variant)

init 1090 python:
    config.language_callbacks['russian'].append(lssb_pixie.enter)
    for _lssb_pixie_language in set(renpy.known_languages()) | {None}:
        if _lssb_pixie_language != 'russian':config.language_callbacks[_lssb_pixie_language].append(lssb_pixie.leave)

screen choice(items):
    variant 'lssb_pixie_ru'
    style_prefix 'choice'
    $ all_refused = bool(items) and all(choice_refused(i) for i in items)
    $ can_leave = all_refused and SceneExit.possible()
    $ choice_top = 120 if renpy.get_screen("overlay_ui") and not HIDE_UI else 10
    fixed:
        ypos choice_top
        ysize 700 - 144 - 30 - 10 - choice_top
        viewport:
            viewport_xfill False
            viewport_yfill False
            xalign 0.5
            yalign 0.5
            scrollbars "vertical"
            vscrollbar_base_bar Frame("gui/inv/vertical_idle_bar_long.png", 0, 10)
            vscrollbar_thumb "gui/inv/vertical_idle_thumb.png"
            vscrollbar_xsize 11
            vscrollbar_unscrollable "hide"
            spacing 10
            mousewheel True
            draggable True
            has vbox
            for i in items:
                $ refuse = (i.kwargs or {}).get("refuse")
                if refuse and not refuse[0].accepts_act(refuse[1]) and (can_leave or not all_refused):
                    $ refused_act = SexAct.get(refuse[1])
                    textbutton lssb_pixie.caption(i.caption) action (None if refused_act.refused_now(refuse[0]) else Function(refused_act.refuse, refuse[0]))
                else:
                    textbutton lssb_pixie.caption(i.caption) action i.action
            if can_leave:
                textbutton _("Stop") action Function(SceneExit.leave)
