# Display-only translation; native game variables and branches stay unchanged.
init 1101 python in lssb_homefive:
    import renpy as engine
    import store
    _constant = True
    variant = 'lssb_homefive_ru'
    strings = {'Sasha': 'Саша', 'Samantha': 'Саманта', '[bree.name]': '[lssb_homefive.bree_name()]', 'Minami': 'Минами', 'Lexi': 'Лекси', 'Cum in her mouth.': 'Кончить ей в рот', 'Cum on her face.': 'Кончить ей на лицо', 'Fuck her ass': 'Трахнуть её в задницу', 'Fuck her pussy': 'Трахнуть её в киску', 'Cum inside': 'Кончить внутрь', 'Pull out': 'Вынуть член'}
    aliases = {'Вытащить': 'Вынуть член'}
    def bree_name():
        return store.lssb_beach.bree_name()
    def caption(value):
        if engine.game.preferences.language != 'russian':return value
        node=engine.game.script.namemap.get(engine.game.context().current)
        filename=getattr(node,'filename','').replace('\\','/').split('/game/')[-1].removeprefix('game/')
        if filename=='ch/harems/home/events/home_harem_bree_lexi_minami_samantha_sasha.rpy':
            return strings.get(value,aliases.get(value,engine.translation.translate_string(value,'russian')))
        return store.lssb_beach.caption(value)
    def enter():
        if variant not in store.config.variants:store.config.variants.insert(0,variant)
    def leave():
        if variant in store.config.variants:store.config.variants.remove(variant)

init 1102 python:
    config.language_callbacks['russian'].append(lssb_homefive.enter)
    for _lssb_homefive_language in set(renpy.known_languages()) | {None}:
        if _lssb_homefive_language != 'russian':config.language_callbacks[_lssb_homefive_language].append(lssb_homefive.leave)

screen choice(items):
    variant 'lssb_homefive_ru'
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
                    textbutton lssb_homefive.caption(i.caption) action (None if refused_act.refused_now(refuse[0]) else Function(refused_act.refuse, refuse[0]))
                else:
                    textbutton lssb_homefive.caption(i.caption) action i.action
            if can_leave:
                textbutton _("Stop") action Function(SceneExit.leave)
