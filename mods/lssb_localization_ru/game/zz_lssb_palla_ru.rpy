# Presentation only. Preserve native names, scene statements and menu actions.
init 1051 python in lssb_palla:
    import renpy as engine
    import store
    _constant = True
    variant = 'lssb_palla_ru'
    strings = {'Take it': 'Согласиться', "It's your call": 'Решать тебе', 'Turn it down for her': 'Отказать за неё', 'Only with me': 'Только со мной', 'Whoever they cast': 'С кем дадут роль', 'Book it': 'Согласиться на съёмку', 'Pass on it': 'Отказаться', 'Wear a condom': 'Надеть презерватив', 'Go bareback': 'Без презерватива', 'Condoms on set': 'На съёмке — презервативы', 'Let them go bareback': 'Пусть снимаются без презервативов', 'Tell him to pull out': 'Пусть успеет вытащить', 'Let him finish inside': 'Пусть кончает внутрь', 'Condoms, all four': 'Все четверо — с презервативами', 'Bareback': 'Без презерватива', 'On her': 'На неё', 'Inside her': 'В неё', "It'd be yours": 'Он был бы твоим', 'Not worth it': 'Оно того не стоит', 'Set the camera up': 'Установить камеру', 'Leave it in the bag': 'Оставить её в сумке', 'Ask Palla on a date': 'Пригласить Паллу на свидание', 'Visit Sasha and Palla at the store': 'Навестить Сашу и Паллу в магазине', 'Ask Palla and Audrey on a date': 'Пригласить Паллу и Одри на свидание', 'Ask Palla, Cassidy and Audrey on a date': 'Пригласить Паллу, Кэссиди и Одри на свидание', 'Ask Palla and Cassidy for some fun': 'Предложить Палле и Кэссиди развлечься', 'Get the electronic crew together (Amy, Palla and Shawn)': 'Собрать любителей электроники: Эми, Паллу и Шона', 'Yes': 'Да', "I'd prefer to go to your place": 'Я бы предпочёл пойти к тебе', 'No': 'Нет', "No. I'm exhausted.": 'Нет. Я вымотался.', "You're better than her": 'Ты лучше неё', 'Then out-work her': 'Тогда работай усерднее неё', "She's cheaper, that's all": 'Она просто дешевле', "Take it. You've earned it": 'Соглашайся. Ты заслужила', "I'm not letting you go": 'Я тебя не отпускаю', "I'm keeping you": 'Я оставляю тебя себе', 'Ten percent and I match them': 'Десять процентов, и я предложу столько же', 'Give me the phone': 'Дай телефон', "You're doing fine on your own": 'Ты и сама неплохо справляешься', 'Says who?': 'Кто сказал?', "You're right": 'Ты права', 'She is gorgeous, though': 'Но она красотка', "You're prettier": 'Ты красивее', 'I could': 'Я бы смог', 'Nobody could': 'Никто бы не смог', '3 guys and some rope': 'Трое парней и верёвка', 'Nobody handles you': 'С тобой никто не справится', "It's the tits. And the ass.": 'Всё дело в сиськах. И в заднице.', 'I actually like you': 'Ты мне действительно нравишься', 'I like a woman on her knees': 'Мне нравится женщина на коленях', 'Both in my arms, you on your knees': 'Обе в моих объятиях, ты на коленях', "Damn that's hot": 'Чёрт, это горячо', 'Would you want in?': 'Ты бы хотела присоединиться?', "I'd never!": 'Да ни за что!', 'Sure': 'Конечно', "I don't want a harem": 'Мне не нужен гарем', 'I only want you': 'Мне нужна только ты', 'So you did fuck her': 'Так ты всё-таки с ней трахалась', "Isn't that a bit slutty": 'Не слишком ли распутно?', 'Yes!': 'Да!', 'Teach me!': 'Научи меня!', 'Forget it!': 'Забудь!', 'Okay, teach me!': 'Ладно, научи!', 'Agree': 'Согласиться', 'Disagree': 'Не согласиться', 'Defend Palla': 'Заступиться за Паллу', 'Defend [bree.name]': 'Заступиться за [bree.name]', 'Compensate': 'Возместить ущерб', 'Carry on regardless': 'Продолжать несмотря ни на что', 'Pay': 'Заплатить', "Don't Pay": 'Не платить', 'Leave': 'Уйти', 'Go in': 'Войти', 'Apologize': 'Извиниться', 'Not a chance': 'Ни за что', "I'd rather get the BJ.": 'Я бы предпочёл минет.', "I'd rather see more of the famous model.": 'Я бы предпочёл поближе рассмотреть знаменитую модель.', 'Forget it': 'Забудь', 'What if I said please?': 'А если скажу «пожалуйста»?', 'Get on your knees, bitch!': 'На колени, сучка!', 'Drop it': 'Закрыть тему', 'Nope!': 'Нет!', 'You could model in person instead, if you like': 'Можешь попозировать лично, если хочешь', 'Grab her wrist and stop her': 'Схватить за запястье и остановить', 'Let her go': 'Отпустить её', 'Kiss her': 'Поцеловать её', "Don't kiss her": 'Не целовать её', 'Fuck off': 'Пошла на хуй', 'Did you just call me bitch?': 'Ты сейчас назвала меня сучкой?', 'Fine': 'Ладно', 'No, fuck off': 'Нет, пошла на хуй', 'Yes, that was worth it': 'Да, оно того стоило', 'No, not playing that game': 'Нет, я в это не играю', 'Try to defuse the situation': 'Попытаться разрядить обстановку', 'Escort Palla out': 'Вывести Паллу', 'Stay clear of this one': 'Не вмешиваться', 'Free booze is free booze!': 'Бесплатная выпивка есть бесплатная выпивка!', 'No thanks': 'Нет, спасибо', 'You said cute twice': 'Ты дважды сказала «милый»', "You're not as cute as the bartender": 'Ты не такая милая, как барменша', 'For a dance? Sure': 'За танец? Конечно', "You'll have to do more than that": 'Одного танца мало', "I don't think so": 'Не думаю', 'Yeah': 'Ага', "Because you're being a bitch tonight": 'Потому что сегодня ты ведёшь себя как стерва', "Just don't feel like it": 'Просто не хочется', "Oh I've got to see this": 'О, я должен это увидеть', 'Still no': 'Всё равно нет', 'Get her a Blue Hawaiian': 'Взять ей «Голубого гавайца»', 'Get her a Blue Hawaii': 'Взять ей «Голубые Гавайи»', "I'll apologize when you stop being a bitch": 'Извинюсь, когда перестанешь стервозничать', 'Maybe I just want to fuck your ass again': 'Может, я просто хочу снова трахнуть тебя в задницу', 'Watching you be a bitch is better than TV': 'Смотреть на твоё стервозничанье интереснее телевизора', 'I kind of like you': 'Ты мне вроде нравишься', 'I was bored': 'Мне было скучно', 'Stop being a bitch': 'Перестань стервозничать', 'Please take the drink': 'Пожалуйста, возьми коктейль', "I'm holding out for you": 'Я жду тебя', "The right girl hasn't come along yet": 'Просто ещё не встретил ту самую', 'Sounds fun': 'Звучит весело', 'Other way around': 'Всё наоборот', 'Describe Palla': 'Описать Паллу', 'Describe opposite of Palla': 'Описать полную противоположность Паллы', "I'm in love with her": 'Я в неё влюблён', "I don't love her": 'Я её не люблю', 'They open at 9': 'Они открываются в девять', "Okay you've had your fun": 'Ладно, повеселилась и хватит', 'Yeah, she likes it': 'Да, ей нравится', 'Not your business': 'Не твоё дело', 'What do you have in mind?': 'Что ты задумала?', 'Set the weight where she says': 'Выставить вес, который она просит', 'Set the weight really high': 'Поставить очень большой вес', 'Set the weight a little high': 'Поставить вес чуть больше', 'Have it your way': 'Будь по-твоему', 'Sit down anyway': 'Всё равно сесть', 'Take the job': 'Принять предложение о работе', 'Stick to your principles': 'Не отступать от принципов', 'Pass': 'Отказаться', "Fine, I'll meet you there": 'Ладно, встретимся там', 'Follow her': 'Пойти за ней', "Enough of her crap, I'm going home": 'Хватит с меня её выходок, иду домой', 'The smart move is to walk away': 'Разумнее уйти', 'One more try': 'Попробовать ещё раз', 'Let her': 'Позволить ей', "Don't let her": 'Не позволить ей', 'Sorry, no': 'Прости, нет', 'Take a shower': 'Принять душ', "I don't smell THAT bad": 'Не ТАК уж плохо я пахну', 'Humor her': 'Подыграть ей', 'Fuck that noise': 'Да ну на хер', 'Make her deep throat': 'Заставить взять глубоко в горло', 'Let her control the pace': 'Позволить ей задавать темп', "I'm done with you": 'С меня хватит', "It was fun, I'm not done": 'Было весело, я ещё не закончил', "I'm down with that": 'Меня это устраивает', 'What if I want more?': 'А если я хочу большего?', 'I want you to be mine and mine alone': 'Хочу, чтобы ты была моей и только моей', 'Friends': 'Друзья', 'Boyfriend/girlfriend': 'Парень и девушка', "You're mine": 'Ты моя', 'Does it matter?': 'Это важно?', 'I already told you': 'Я уже сказал', 'I want you all to myself': 'Хочу тебя только для себя', "I don't care who else you see": 'Мне всё равно, с кем ещё ты встречаешься', 'Leave her alone': 'Оставь её в покое', 'Hit him first': 'Ударить первым', 'No need for violence!': 'Без насилия!', 'Offer to cover her rent': 'Предложить оплатить её аренду', 'Say goodbye to this weirdo': 'Попрощаться с этой чудачкой', "Let's do it!": 'Давай!', "I've changed my mind": 'Я передумал', "Okay, I'll do it": 'Ладно, я согласен', 'I guess this is goodbye': 'Видимо, это прощание', 'Of course!': 'Конечно!', "I'm content": 'Меня всё устраивает', "We'll be great parents": 'Мы будем отличными родителями', 'This is too much for you, let it go': 'Тебе это не по силам, откажись', 'Be falsely enthusiastic': 'Изобразить восторг', 'Be honest with her': 'Быть честным с ней', 'Choose the first one': 'Выбрать первый', 'Choose the second one': 'Выбрать второй', "It's too hard to choose one or another": 'Слишком трудно выбрать', 'Be nice, take the bill': 'Быть любезным, оплатить счёт', "No way girl, I'm not paying": 'Ни за что, я не плачу', 'Take your phone out and do the same': 'Достать телефон и сделать то же самое', "Ask her if she's gonna drink it at some point": 'Спросить, собирается ли она это пить', 'Pull out': 'Вытащить', 'Cum inside': 'Кончить внутрь', 'Spend 50{image=gui/icons/icon_money.png}': 'Потратить 50{image=gui/icons/icon_money.png}', 'Spend 100{image=gui/icons/icon_money.png}': 'Потратить 100{image=gui/icons/icon_money.png}', 'Spend 200{image=gui/icons/icon_money.png}': 'Потратить 200{image=gui/icons/icon_money.png}', 'Spend 400{image=gui/icons/icon_money.png}': 'Потратить 400{image=gui/icons/icon_money.png}', 'Spend 800{image=gui/icons/icon_money.png}': 'Потратить 800{image=gui/icons/icon_money.png}', 'Spend 1600{image=gui/icons/icon_money.png}': 'Потратить 1600{image=gui/icons/icon_money.png}', 'Fuck her ass': 'Трахнуть её в задницу', 'Fuck her pussy': 'Трахнуть её в киску', "Choose to fuck in Palla's room": 'Выбрать комнату Паллы', "Choose to fuck in Shawn's room": 'Выбрать комнату Шона', 'Start with a blowjob': 'Начать с минета', 'Just fuck her': 'Сразу трахнуть её', 'Swallow': 'В рот, чтобы проглотила', 'Facial': 'На лицо', 'Choose to fuck on the balcony': 'Выбрать балкон', 'Let her have some control': 'Дать ей немного контроля', 'Spank her': 'Отшлёпать её', 'Fuck her': 'Трахнуть её', 'Cowgirl': 'Наездница', 'Missionary': 'Миссионерская', 'Doggy': 'Раком', 'Standing': 'Стоя', 'Ignore it': 'Не обращать внимания', 'Roommates are off limits!': 'Соседок не трогать!', 'Kick her out': 'Выгнать её', 'Be nicer': 'Быть помягче', 'Make her strip': 'Заставить её раздеться', "I'm serious, get out": 'Я серьёзно, уходи', 'Fuck her from behind': 'Трахнуть её сзади', 'Fuck her on her back': 'Трахнуть её на спине', 'Let her be on top': 'Позволить ей быть сверху', 'Fuck her pussy with a condom': 'Трахнуть её в киску с презервативом', 'Fuck her pussy raw': 'Трахнуть её в киску без презерватива', 'Stay': 'Остаться', 'You should leave': 'Тебе лучше уйти', 'You should sleep here': 'Останься ночевать', "Smokin'": 'Огонь', 'Not as hot as you': 'Не такая горячая, как ты', 'Not really': 'Не особо', 'Sounds hot': 'Звучит горячо', "I don't need that": 'Мне это не нужно', 'Yes, but not with her': 'Да, но не с ней', 'It makes you beautiful': 'Так ты ещё красивее', 'To mark you': 'Чтобы пометить тебя', 'I have a thing for them': 'Меня это заводит', 'Cum outside': 'Кончить снаружи', 'Cum on her face': 'Кончить ей на лицо', 'Cum in her mouth': 'Кончить ей в рот', 'If it keeps your career going...': 'Если это поможет карьере...', "You're right, those tits are for me to ogle": 'Ты права, любоваться этими сиськами должен я', 'Sign with them': 'Подписать с ними контракт', 'Pass on this studio': 'Отказаться от этой студии', 'Say something to him': 'Сделать ему замечание', 'Have a quiet word': 'Поговорить с ним наедине', 'Let her handle it': 'Пусть сама разберётся', 'Tell me you fixed hers right back': 'Скажи, что поправила ей в ответ', 'Tell me you shut her down': 'Скажи, что ты её отшила', 'Ask whether she danced back': 'Спросить, ответила ли она танцем', 'Tell her that sounds like a move': 'Сказать, что это похоже на подкат', 'Call me Fuckface': 'Называй меня «хреномордый»', 'Stop calling me Fuckface': 'Перестань звать меня «хреномордый»', 'Cancel': 'Отмена'}
    nicknames = {'fuckface':'хреномордый',
        'master':'господин','daddy':'папочка','honey':'милый','sweetie':'милый','husband':'муж'}
    aliases = {'fuckface':'fuckface'}

    def hero_name():
        return display_name(store.hero.name)

    def display_name(value):
        who = engine.exports.last_say().who
        speaker = who.name.lower().replace('_name','') if who and hasattr(who,'name') else None
        chosen = store.palla.flags.mikeNickname
        if speaker == 'palla' and store.hero.gender == 'male' and chosen:
            if str(chosen).lower() == str(value).lower():
                key = str(value).lower()
                return nicknames[key] if key in nicknames else value
            for key,group in aliases.items():
                if chosen in getattr(store,'nickname_'+group,()) and str(value).lower()==key:
                    return nicknames[key]
        return value

    def action_text(value):
        return {'kissing':'целую','groping':'лапаю','heading off to bed with':'увожу в постель'}.get(value,value)

    def time_text(value):
        return {'Hello':'Привет','Good morning':'Доброе утро','Good afternoon':'Добрый день','Good evening':'Добрый вечер'}.get(value,value)

    def palla_nickname(value):
        return {'Palla':'Палла','Sexy':'сексапильная','Gorgeous':'красотка','Bitch':'стерва','Beautiful':'красавица'}.get(value,value)

    def job_name(value):
        return {'Heirloom':'Хэрлум','Boréale':'Бореаль','Chronicle Clothing':'Хроникл','Flair':'Флэр','Grandeur':'Грандёр','Prodigy':'Продиджи','Escape Collection':'Эскейп','Anomalie':'Аномали'}.get(value,value)

    def caption(value):
        if engine.game.preferences.language != 'russian':return value
        node = engine.game.script.namemap.get(engine.game.context().current)
        filename = getattr(node,'filename','').replace('\\','/').split('/game/')[-1].removeprefix('game/')
        if filename.startswith('ch/palla/'):return strings.get(value,value)
        return store.lssb_natalie.caption(value)

    def enter():
        if variant not in store.config.variants:store.config.variants.insert(0,variant)

    def leave():
        if variant in store.config.variants:store.config.variants.remove(variant)

init 1052 python:
    config.language_callbacks['russian'].append(lssb_palla.enter)
    for _lssb_palla_language in set(renpy.known_languages()) | {None}:
        if _lssb_palla_language != 'russian':
            config.language_callbacks[_lssb_palla_language].append(lssb_palla.leave)

screen choice(items):
    variant 'lssb_palla_ru'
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
                    textbutton lssb_palla.caption(i.caption) action (None if refused_act.refused_now(refuse[0]) else Function(refused_act.refuse, refuse[0]))
                else:
                    textbutton lssb_palla.caption(i.caption) action i.action
            if can_leave:
                textbutton _("Stop") action Function(SceneExit.leave)
