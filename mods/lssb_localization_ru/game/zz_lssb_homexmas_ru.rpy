# Display-only translation; native game variables and branches stay unchanged.
init 1115 python in lssb_homexmas:
    import renpy as engine
    import store
    _constant = True
    variant = 'lssb_homexmas_ru'
    strings = {'Offer style clothes': 'Подарить стильную одежду', 'Offer gym clothes': 'Подарить спортивную одежду', 'Offer ear-plugs': 'Подарить беруши', 'Offer an amp': 'Подарить усилитель', 'Offer warm clothes': 'Подарить тёплую одежду', 'Offer light clothes': 'Подарить лёгкую одежду', 'Offer white panties': 'Подарить белые трусики', 'Offer blue panties': 'Подарить синие трусы', 'Offer an old picture of you': 'Подарить вашу старую фотографию', 'Offer a new picture of you': 'Подарить вашу новую фотографию'}
    aliases = {'Предложить стильную одежду': 'Подарить стильную одежду', 'Предложить спортивную одежду': 'Подарить спортивную одежду', 'Предложить беруши': 'Подарить беруши', 'Предложить усилитель': 'Подарить усилитель', 'Предложить тёплую одежду': 'Подарить тёплую одежду', 'Предложить лёгкую одежду': 'Подарить лёгкую одежду', 'Предложить белые трусики': 'Подарить белые трусики', 'Предложить синие трусики': 'Подарить синие трусы', 'Предложить старую фотографию себя': 'Подарить вашу старую фотографию', 'Предложить новую фотографию себя': 'Подарить вашу новую фотографию'}
    def bree_name():
        return store.lssb_beach.bree_name()
    def caption(value):
        if engine.game.preferences.language != 'russian':return value
        node=engine.game.script.namemap.get(engine.game.context().current)
        filename=getattr(node,'filename','').replace('\\','/').split('/game/')[-1].removeprefix('game/')
        if filename=='ch/harems/home/events/home_harem_xmas_party.rpy':
            return strings.get(value,aliases.get(value,engine.translation.translate_string(value,'russian')))
        return store.lssb_homesam.caption(value)
    def enter():
        if variant not in store.config.variants:store.config.variants.insert(0,variant)
    def leave():
        if variant in store.config.variants:store.config.variants.remove(variant)

init 1116 python:
    config.language_callbacks['russian'].append(lssb_homexmas.enter)
    for _lssb_homexmas_language in set(renpy.known_languages()) | {None}:
        if _lssb_homexmas_language != 'russian':config.language_callbacks[_lssb_homexmas_language].append(lssb_homexmas.leave)

screen choice(items):
    variant 'lssb_homexmas_ru'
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
                    textbutton lssb_homexmas.caption(i.caption) action (None if refused_act.refused_now(refuse[0]) else Function(refused_act.refuse, refuse[0]))
                else:
                    textbutton lssb_homexmas.caption(i.caption) action i.action
            if can_leave:
                textbutton _("Stop") action Function(SceneExit.leave)
