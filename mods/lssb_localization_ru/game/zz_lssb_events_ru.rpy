# Display-only translation; native game variables and branches stay unchanged.
init 1063 python in lssb_events:
    import renpy as engine
    import store
    _constant = True
    variant = 'lssb_events_ru'
    strings = {'Be positive': 'Подбодрить', 'Be negative': 'Высказать недовольство', 'Be angry': 'Разозлиться', 'Try to be positive': 'Попытаться подбодрить', 'Try to remain neutral': 'Постараться сохранить нейтралитет', 'Push him': 'Толкнуть его', "Don't push him": 'Не толкать его', 'Pay for her order': 'Оплатить её заказ', 'Find an empty seat': 'Найти свободный столик', 'Ayesha is a professional wrestler': 'Айша — профессиональная рестлерша', 'Ayesha is a personal trainer': 'Айша — персональный тренер', 'Emma, we can go to one of her shows': 'Эмма, можем сходить на её шоу', 'Emma, you should try a wrestling class once': 'Эмма, попробуй сходить на занятие по рестлингу', "Ask if she's a new employee": 'Спросить, новая ли она сотрудница', 'Compliment her': 'Сделать ей комплимент', 'Ask if she crashed the party': 'Спросить, пробралась ли она на вечеринку', 'Joke': 'Пошутить', 'Say Thank you.': 'Сказать «спасибо»', 'Say about time you noticed.': 'Сказать: «Наконец-то ты заметила»', 'Say nothing.': 'Промолчать', 'No (Never meet Alexis again)': 'Нет (больше никогда не встречаться с Алексис)', 'Yes': 'Да', 'Inappropriate': 'Неуместно', 'Stunning': 'Потрясающе', 'Refuse (Never meet Harmony again)': 'Отказаться (больше никогда не встречаться с Хармони)', 'Accept': 'Согласиться', 'Masturbate in the bathroom': 'Мастурбировать в туалете', 'Wait until you get home (Never meet Harmony again)': 'Подождать до дома (больше никогда не встречаться с Хармони)', 'Imagine her sucking you off': 'Представить, как она отсасывает', 'Imagine getting to know her': 'Представить, как узнаёшь её ближе', 'Follow her': 'Последовать за ней', "Don't follow her (Never meet Lexi again)": 'Не следовать за ней (больше никогда не встречаться с Лекси)', 'Stand up to her': 'Дать ей отпор', 'Apologise': 'Извиниться', 'Protect yourself': 'Защитить себя', 'Protect [bree.name]': 'Защитить [bree.name]', "It's alright, I understand.": 'Всё хорошо, я понимаю.', 'You should really tell me before you run off next time.': 'В следующий раз предупреди меня, прежде чем убегать.', 'Ask about university': 'Спросить об университете', 'Ask about work': 'Спросить о работе', 'Ask about Ryan': 'Спросить о Райане', 'Literature': 'Литература', 'Nursing': 'Сестринское дело', 'Education': 'Педагогика', 'Have fun.': 'Развлекайся.', 'Make sure you come to pick up your stuff.': 'Не забудь забрать свои вещи.', 'I like dogs': 'Мне нравятся собаки', 'I prefer cats': 'Я предпочитаю кошек', 'Why not both?': 'Почему бы не завести обоих?', 'No animals!': 'Никаких животных!', 'Of course I am': 'Конечно', 'Keep calm': 'Сохранять спокойствие', 'Meh...': 'Ну такое...', 'I like the golden retriever': 'Мне нравится золотистый ретривер', 'I like the pug': 'Мне нравится мопс', 'Let [bree.name] choose': 'Пусть выберет [bree.name]', "Zack's great": 'Зак — отличная кличка', 'Bruce seems fine': 'Брюс вполне подходит', 'Let me think': 'Дайте подумать', 'Yeah!!!': 'Да!!!', "Let's stay calm": 'Давай сохранять спокойствие', 'Why not the black cat': 'Почему бы не взять чёрного кота?', 'I like this ball of fur': 'Мне нравится этот комок шерсти', 'Let Sasha choose': 'Пусть выберет Саша', 'Nicky suits it': 'Никки ему подходит', 'Hum... Lennie, I like it': 'Хм... Ленни, мне нравится', 'No': 'Нет', 'My place': 'Ко мне', 'Your place': 'К тебе', "No. I'm exhausted.": 'Нет. Я вымотан.', 'Use protection': 'Надеть презерватив', "Don't use protection": 'Не надевать презерватив', 'Cum inside': 'Кончить внутрь', 'Pull out': 'Вытащить', 'Let him cum inside': 'Позволить ему кончить внутрь', 'Pull him out': 'Вытащить его', 'Ignore it': 'Проигнорировать', 'Read it': 'Прочитать', 'No, sorry.': 'Нет, извини.', 'Yeah, sure.': 'Да, конечно.'}
    aliases = {'Отнестись положительно': 'Подбодрить', 'Отнестись отрицательно': 'Высказать недовольство', 'Попытаться мыслить позитивно': 'Попытаться подбодрить', 'Надавить на него': 'Толкнуть его', 'Не давить на него': 'Не толкать его', 'Найти свободное место': 'Найти свободный столик', 'Айша — профессиональная рестлерша': 'Айша — профессиональная рестлерша', 'Айша — персональный тренер': 'Айша — персональный тренер', 'Эмма, мы можем сходить на одно из её шоу': 'Эмма, можем сходить на её шоу', 'Эмма, тебе как-нибудь стоит попробовать занятие по рестлингу': 'Эмма, попробуй сходить на занятие по рестлингу', 'Ничего не говорить': 'Промолчать', 'Всё хорошо, я понимаю': 'Всё хорошо, я понимаю.', 'В следующий раз тебе стоит предупредить меня, прежде чем убегать': 'В следующий раз предупреди меня, прежде чем убегать.', 'Развлекайся': 'Развлекайся.', 'Не забудь забрать свои вещи': 'Не забудь забрать свои вещи.', 'Позволить [bree.name] выбрать': 'Пусть выберет [bree.name]', 'Зак отличный': 'Зак — отличная кличка', 'Брюс вроде нормальный': 'Брюс вполне подходит', 'Дай подумать': 'Дайте подумать', 'Почему не чёрный кот?': 'Почему бы не взять чёрного кота?', 'Позволить Саше выбрать': 'Пусть выберет Саша', 'Ники ему подходит': 'Никки ему подходит', 'У меня': 'Ко мне', 'У тебя': 'К тебе', 'Нет. Я вымотан': 'Нет. Я вымотан.', 'Использовать защиту': 'Надеть презерватив', 'Не использовать защиту': 'Не надевать презерватив'}
    display_terms = {'[outfits[i]]': '[outfits[i]]', 'ahegao': 'Ахэгао', 'angry': 'Злость', 'annoyed': 'Раздражение', 'apron': 'Фартук', 'beat': 'Побои', 'bikini': 'Бикини', 'blank': 'Отсутствующее выражение', 'blush': 'Румянец', 'blushhappy': 'Радость и румянец', 'bored': 'Скука', 'bowsette': 'Боузетта', 'bruised': 'Синяки', 'bubblegum': 'Жвачка', 'casual': 'Повседневная одежда', 'casual collar': 'Повседневная одежда с ошейником', 'casual flare': 'Повседневная одежда (flare)', 'casual topless': 'Повседневная одежда без верха', 'chinese': 'Китайский наряд', 'christmas': 'Рождественский наряд', 'confused': 'Растерянность', 'constipated': 'Запор', 'cosplay': 'Косплей', 'cowkini': 'Бикини с коровьим принтом', 'crazyhappy': 'Безумная радость', 'crazysad': 'Безумная печаль', 'cry': 'Плач', 'curious': 'Любопытство', 'daddy': 'Наряд «Папочка»', 'date': 'Наряд для свидания', 'dazed': 'Ошеломление', 'dreamy': 'Мечтательность', 'embarrassed': 'Смущение', 'evil': 'Злорадство', 'fear': 'Страх', 'fight': 'Наряд для боя', 'flirt': 'Флирт', 'gloomy': 'Мрачность', 'gold sexyswimsuit': 'Золотой откровенный купальник', 'gold swimsuit': 'Золотой купальник', 'halloween': 'Хэллоуинский наряд', 'happy': 'Радость', 'hesitating': 'Нерешительность', 'hunt': 'Охотничий взгляд', 'impressed': 'Впечатление', 'innocentcasual': 'Скромная повседневная одежда', 'innocentdate': 'Скромный наряд для свидания', 'innocentswimsuit': 'Скромный купальник', 'invisible': 'Невидимая одежда', 'jail': 'Тюремная одежда', 'joke': 'Шутка', 'karate': 'Карате', 'lollipop': 'Леденец', 'lose': 'Поражение', 'maid': 'Костюм горничной', 'mean': 'Язвительность', 'mindless': 'Без мыслей', 'mouthful': 'Полный рот', 'naked': 'Без одежды', 'normal': 'Обычное выражение', 'nun': 'Монашеское облачение', 'pain': 'Боль', 'pinkmaid': 'Розовый костюм горничной', 'pleased': 'Довольство', 'pleasure': 'Наслаждение', 'punk': 'Панк', 'puredate': 'Невинный наряд для свидания', 'rpg': 'Костюм для ролевой игры', 'sad': 'Печаль', 'sadhappy': 'Радость сквозь печаль', 'sadsmile': 'Грустная улыбка', 'scared': 'Испуг', 'seductive': 'Соблазнение', 'sexycasual': 'Откровенная повседневная одежда', 'sexydate': 'Сексуальный наряд для свидания', 'sexynun': 'Сексуальная монахиня', 'sexyswimsuit': 'Откровенный купальник', 'sexywork': 'Сексуальный рабочий наряд', 'shout': 'Крик', 'shy': 'Застенчивость', 'sleep': 'Сон', 'sleepy': 'Сонливость', 'sluttydate': 'Вызывающий наряд для свидания', 'smile': 'Улыбка', 'sport': 'Спортивная одежда', 'stripper': 'Наряд стриптизёрши', 'stuned': 'Оцепенение', 'suit': 'Костюм', 'surprised': 'Удивление', 'swimsuit': 'Купальник', 'swimsuit glasses': 'Купальник и очки', 'talkative': 'Разговор', 'tehe': 'Хихиканье', 'thumb': 'Большой палец вверх', 'towel': 'Полотенце', 'underwear': 'Нижнее бельё', 'unpleased': 'Недовольство', 'upset': 'Огорчение', 'vangry': 'Ярость', 'wedding': 'Свадебный наряд', 'weird': 'Странное выражение', 'whining': 'Нытьё', 'wink': 'Подмигивание', 'work': 'Рабочая одежда', 'worried': 'Беспокойство', 'wow': 'Восторг', 'yandere': 'Яндере', 'yawn': 'Зевок', 'casual (a / bbis)': 'Повседневная одежда (a / bbis)', 'casual (b / c / d)': 'Повседневная одежда (b / c / d)', 'cosplay (a / bbis)': 'Косплей (a / bbis)', 'cosplay (b / c / d)': 'Косплей (b / c / d)', 'date (a / bbis)': 'Наряд для свидания (a / bbis)', 'date (b / c / d)': 'Наряд для свидания (b / c / d)', 'halloween (a / bbis)': 'Хэллоуинский наряд (a / bbis)', 'halloween (b / c / d)': 'Хэллоуинский наряд (b / c / d)', 'naked (a / bbis)': 'Без одежды (a / bbis)', 'naked (b / c / d)': 'Без одежды (b / c / d)', 'sexydate (a / bbis)': 'Сексуальный наряд для свидания (a / bbis)', 'sexydate (b / c / d)': 'Сексуальный наряд для свидания (b / c / d)', 'sexyswimsuit (a / bbis)': 'Откровенный купальник (a / bbis)', 'sexyswimsuit (b / c / d)': 'Откровенный купальник (b / c / d)', 'sluttydate (a / bbis)': 'Вызывающий наряд для свидания (a / bbis)', 'sluttydate (b / c / d)': 'Вызывающий наряд для свидания (b / c / d)', 'sport (a / bbis)': 'Спортивная одежда (a / bbis)', 'sport (b / c / d)': 'Спортивная одежда (b / c / d)', 'swimsuit (a / bbis)': 'Купальник (a / bbis)', 'swimsuit (b / c / d)': 'Купальник (b / c / d)', 'wedding (a / bbis)': 'Свадебный наряд (a / bbis)', 'wedding (b / c / d)': 'Свадебный наряд (b / c / d)', 'work (a / bbis)': 'Рабочая одежда (a / bbis)', 'work (b / c / d)': 'Рабочая одежда (b / c / d)'}
    def display_term(value):
        return display_terms.get(value,value)
    def date_day(value):
        if value=='this':return 'сегодня'
        if value=='tomorrow':return 'завтра'
        if value.startswith('next '):
            day=value[5:]
            for original,translated in store.lssb_common.weekdays.items():
                if day.lower() in (original.lower(),engine.translation.translate_string(original,'russian').lower()):
                    return 'в ближайший '+translated if original in ('Monday','Tuesday','Thursday') else 'в ближайшую '+translated if original in ('Wednesday','Friday','Saturday') else 'в ближайшее '+translated
        return value
    def date_hour(value):
        return {'afternoon':'днём','evening':'вечером'}.get(value,value)
    def caption(value):
        if engine.game.preferences.language != 'russian':return value
        node=engine.game.script.namemap.get(engine.game.context().current)
        filename=getattr(node,'filename','').replace('\\','/').split('/game/')[-1].removeprefix('game/')
        if filename.startswith(('ev/','dlc_lively/','ch/gen_full/')):
            return strings.get(value,aliases.get(value,engine.translation.translate_string(value,'russian')))
        return store.lssb_world.caption(value)
    def enter():
        if variant not in store.config.variants:store.config.variants.insert(0,variant)
    def leave():
        if variant in store.config.variants:store.config.variants.remove(variant)

init 1064 python:
    config.language_callbacks['russian'].append(lssb_events.enter)
    for _lssb_events_language in set(renpy.known_languages()) | {None}:
        if _lssb_events_language != 'russian':config.language_callbacks[_lssb_events_language].append(lssb_events.leave)

screen choice(items):
    variant 'lssb_events_ru'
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
                    textbutton lssb_events.caption(i.caption) action (None if refused_act.refused_now(refuse[0]) else Function(refused_act.refuse, refuse[0]))
                else:
                    textbutton lssb_events.caption(i.caption) action i.action
            if can_leave:
                textbutton _("Stop") action Function(SceneExit.leave)
