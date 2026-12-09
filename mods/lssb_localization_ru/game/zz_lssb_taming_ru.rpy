# Display-only translation; native game variables and branches stay unchanged.
init 1093 python in lssb_taming:
    import renpy as engine
    import store
    _constant = True
    variant = 'lssb_taming_ru'
    strings = {'Let Kylie rage at the waitress': 'Позволить Кайли наорать на официантку', 'Let Ayesha put Kylie in her place': 'Позволить Айше поставить Кайли на место', 'Take control of the situation': 'Взять ситуацию под контроль', 'Go home': 'Пойти домой', 'Go to the night club': 'Пойти в ночной клуб', 'Go to the bar': 'Пойти в бар', 'Go to the dance floor': 'Пойти на танцпол', 'Dance with Ayesha': 'Танцевать с Айшей', 'Dance with Kylie': 'Танцевать с Кайли', 'Stay longer': 'Остаться подольше', 'Call it a night': 'Закончить вечер', 'Ask for a blowjob': 'Попросить минет', 'Just fuck them': 'Просто трахнуть их', 'Fuck Ayesha': 'Трахнуть Айшу', 'Fuck Kylie': 'Трахнуть Кайли', 'Fuck Kylie too': 'Трахнуть и Кайли', "I'm too tired": 'Я слишком устал', 'Deny her tonight': 'Сегодня ей отказать', 'Fuck Ayesha too': 'Трахнуть и Айшу', 'Fuck her ass': 'Трахнуть её в задницу', 'Fuck her pussy': 'Трахнуть её в киску', 'Use the rope': 'Использовать верёвку', 'Cum inside': 'Кончить внутрь', 'Pull out': 'Вынуть член', 'Use protection': 'Использовать защиту', "Don't use protection": 'Не использовать защиту', 'Explain yourself': 'Объясниться', "Kylie's crazy": 'Кайли ненормальная', 'Ayesha needs to cool down': 'Айше нужно успокоиться', 'Shut up! Both of you': 'Заткнитесь! Обе', 'Shut Kylie up': 'Заткнуть Кайли', "Ayesha, it's just a joke": 'Айша, это просто шутка', 'A whale for Ayesha and a shark for Kylie': 'Кит для Айши и акула для Кайли', 'A mermaid for Ayesha and a mermaid for Kylie': 'Русалка для Айши и русалка для Кайли', 'A mermaid for Ayesha and a shark for Kylie': 'Русалка для Айши и акула для Кайли', 'A mermaid for Kylie and a whale for Ayesha': 'Русалка для Кайли и кит для Айши', 'Order something for everyone': 'Заказать что-нибудь для всех', 'Order seafood': 'Заказать морепродукты', 'Order steak': 'Заказать стейк', 'Deal with it': 'Разобраться с ситуацией', 'Blame Kylie': 'Обвинить Кайли', 'Blame Ayesha': 'Обвинить Айшу', 'Pick up the bill': 'Оплатить счёт', 'Split the bill': 'Разделить счёт', 'Let Ayesha pick up the tab': 'Позволить Айше оплатить счёт', 'Let Kylie pick up the tab': 'Позволить Кайли оплатить счёт', 'Ayesha! Shut up!': 'Айша! Заткнись!', 'Kylie! Shut up!': 'Кайли! Заткнись!', 'Show them a real stone skim': 'Показать, как пускают блинчики', 'Play peacemaker': 'Попытаться всех примирить', "Praise Ayesha's performance": 'Похвалить бросок Айши', 'Sympathise with Kylie': 'Посочувствовать Кайли', 'Make a wish': 'Загадать желание', "Don't make a wish": 'Не загадывать желание', "Ayesha, I'm disappointed": 'Айша, я разочарован', "Kylie, I'm disappointed": 'Кайли, я разочарован', 'Use blindfold': 'Использовать повязку на глаза', 'Do not use blindfold': 'Не использовать повязку на глаза', 'Let Ayesha use Kylie': 'Позволить Айше использовать Кайли', "Ayesha fucks Kylie's pussy": 'Айша трахает киску Кайли', "Ayesha fucks Kylie's ass": 'Айша трахает Кайли в задницу', 'Ayesha stays inside': 'Айша остаётся внутри', 'Ayesha pulls out': 'Айша вынимает страпон', "Pull out of Kylie's ass": 'Вынуть член из попки Кайли'}
    aliases = {'Позволить Айше поставить Кайли на место': 'Позволить Айше поставить Кайли на место', 'Танцевать с Айшей': 'Танцевать с Айшей', 'Трахнуть Айшу': 'Трахнуть Айшу', 'Трахнуть и Айшу': 'Трахнуть и Айшу', 'Вытащить': 'Вынуть член', 'Айше нужно остыть': 'Айше нужно успокоиться', 'Айша, это просто шутка': 'Айша, это просто шутка', 'Кит для Айши и акула для Кайли': 'Кит для Айши и акула для Кайли', 'Русалка для Айши и русалка для Кайли': 'Русалка для Айши и русалка для Кайли', 'Русалка для Айши и акула для Кайли': 'Русалка для Айши и акула для Кайли', 'Русалка для Кайли и кит для Айши': 'Русалка для Кайли и кит для Айши', 'Смириться': 'Разобраться с ситуацией', 'Обвинить Айшу': 'Обвинить Айшу', 'Позволить Айше оплатить счёт': 'Позволить Айше оплатить счёт', 'Айша! Заткнись!': 'Айша! Заткнись!', 'Показать им настоящий бросок камня по воде': 'Показать, как пускают блинчики', 'Похвалить выступление Айши': 'Похвалить бросок Айши', 'Айша, я разочарован': 'Айша, я разочарован', 'Позволить Айше использовать Кайли': 'Позволить Айше использовать Кайли', 'Айша трахает киску Кайли': 'Айша трахает киску Кайли', 'Айша трахает Кайли в задницу': 'Айша трахает Кайли в задницу', 'Айша остаётся внутри': 'Айша остаётся внутри', 'Айша вытаскивает': 'Айша вынимает страпон', 'Вытащить из задницы Кайли': 'Вынуть член из попки Кайли'}
    def caption(value):
        if engine.game.preferences.language != 'russian':return value
        node=engine.game.script.namemap.get(engine.game.context().current)
        filename=getattr(node,'filename','').replace('\\','/').split('/game/')[-1].removeprefix('game/')
        if filename=='ch/harems_full/taming/events.rpy':
            return strings.get(value,aliases.get(value,engine.translation.translate_string(value,'russian')))
        return store.lssb_sporty.caption(value)
    def enter():
        if variant not in store.config.variants:store.config.variants.insert(0,variant)
    def leave():
        if variant in store.config.variants:store.config.variants.remove(variant)

init 1094 python:
    config.language_callbacks['russian'].append(lssb_taming.enter)
    for _lssb_taming_language in set(renpy.known_languages()) | {None}:
        if _lssb_taming_language != 'russian':config.language_callbacks[_lssb_taming_language].append(lssb_taming.leave)

screen choice(items):
    variant 'lssb_taming_ru'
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
                    textbutton lssb_taming.caption(i.caption) action (None if refused_act.refused_now(refuse[0]) else Function(refused_act.refuse, refuse[0]))
                else:
                    textbutton lssb_taming.caption(i.caption) action i.action
            if can_leave:
                textbutton _("Stop") action Function(SceneExit.leave)
