# Display-only grammar. Native properties, names and variables remain unchanged.
init 1059 python in lssb_common:
    import renpy as engine
    import store
    _constant = True
    variant = 'lssb_common_ru'
    strings = {'Aletta': 'Алетта', 'Audrey': 'Одри', 'Shiori': 'Сиори', 'Lavish': 'Лавиш', 'Nobody': 'Никто', 'Sasha': 'Саша', '[bree.name]': '[bree.name]', 'Minami': 'Минами', 'Samantha': 'Саманта', 'Lexi': 'Лекси', 'Cassidy': 'Кэссиди', 'Cherie': 'Шери', 'Cancel': 'Отмена', 'Aletta should wear her sexy uniform': 'Алетта должна носить свою сексуальную униформу', 'Aletta should not wear her sexy uniform anymore': 'Алетта больше не должна носить сексуальную униформу', 'Aletta should remove her top at work': 'Алетта должна снимать верх на работе', 'Aletta should put her top back': 'Алетта должна снова надевать верх', 'Aletta should remove her bottoms at work': 'Алетта должна снимать низ на работе', 'Aletta should put her bottom back on': 'Алетта должна снова надевать низ', 'Aletta should remove her uniform at work': 'Алетта должна снимать униформу на работе', 'Aletta should put her uniform back': 'Алетта должна снова надевать униформу', 'Back': 'Назад', 'Audrey should wear her sexy uniform': 'Одри должна носить свою сексуальную униформу', 'Audrey should not wear her sexy uniform anymore': 'Одри больше не должна носить сексуальную униформу', 'Audrey should remove her top at work': 'Одри должна снимать верх на работе', 'Audrey should put her top back': 'Одри должна снова надевать верх', 'Audrey should remove her bottoms at work': 'Одри должна снимать низ на работе', 'Audrey should put her bottom back on': 'Одри должна снова надевать низ', 'Audrey should remove her uniform at work': 'Одри должна снимать униформу на работе', 'Audrey should put her uniform back': 'Одри должна снова надевать униформу', 'Cassidy should remove her top': 'Кэссиди должна снять верх', 'Cassidy should put her top back': 'Кэссиди должна снова надеть верх', 'Cassidy should remove her bottoms': 'Кэссиди должна снять низ', 'Cassidy should put her bottom back on': 'Кэссиди должна снова надеть низ', 'Cassidy should remove her outfit': 'Кэссиди должна снять наряд', 'Cassidy should put her outfit back': 'Кэссиди должна снова надеть наряд', 'Cherie should not wear anything at work': 'Шери должна ходить на работе голой', 'Cherie should put her dress back on': 'Шери должна снова надеть платье', 'Lavish should wear her sexy uniform': 'Лавиш должна носить свою сексуальную униформу', 'Lavish should not wear her sexy uniform anymore': 'Лавиш больше не должна носить сексуальную униформу', 'Lavish should remove her top at work': 'Лавиш должна снимать верх на работе', 'Lavish should put her top back': 'Лавиш должна снова надевать верх', 'Lavish should remove her bottoms at work': 'Лавиш должна снимать низ на работе', 'Lavish should put her bottom back on': 'Лавиш должна снова надевать низ', 'Lavish should remove her uniform at work': 'Лавиш должна снимать униформу на работе', 'Lavish should put her uniform back': 'Лавиш должна снова надевать униформу', 'Shiori should wear her sexy uniform': 'Сиори должна носить свою сексуальную униформу', 'Shiori should not wear her sexy uniform anymore': 'Сиори больше не должна носить сексуальную униформу', 'Shiori should remove her top at work': 'Сиори должна снимать верх на работе', 'Shiori should put her top back': 'Сиори должна снова надевать верх', 'Shiori should remove her bottoms at work': 'Сиори должна снимать низ на работе', 'Shiori should put her bottom back on': 'Сиори должна снова надевать низ', 'Shiori should remove her uniform at work': 'Сиори должна снимать униформу на работе', 'Shiori should put her uniform back': 'Сиори должна снова надевать униформу', 'Do something for me': 'Сделай кое-что для меня', 'About what we call each other': 'О том, как нам называть друг друга', 'About how you behave around me': 'О твоём поведении рядом со мной', 'About birth control': 'О контрацепции', 'About your body/appearance': 'О твоём теле и внешности', 'Give me some money': 'Дай мне немного денег', 'Clean this room': 'Убери эту комнату', 'Clean the pool': 'Почисти бассейн', 'Do the dishes': 'Помой посуду', 'Work extra hours at the strip club': 'Поработай сверхурочно в стрип-клубе', 'Stop working at the strip club': 'Перестань работать в стрип-клубе', 'Ask me out sometime': 'Как-нибудь пригласи меня на свидание', 'Stop asking me out': 'Перестань приглашать меня на свидания', 'Call me Master': 'Называй меня Господином', 'Stop calling me Master': 'Перестань называть меня Господином', 'Call me Daddy': 'Называй меня Папочкой', 'Stop calling me Daddy': 'Перестань называть меня Папочкой', 'Call me Sweetie': 'Называй меня Милым', 'Stop calling me Sweetie': 'Перестань называть меня Милым', 'Call me Handsome': 'Называй меня Красавчиком', 'Stop calling me Handsome': 'Перестань называть меня Красавчиком', 'Call me Bro': 'Называй меня «братан»', 'Stop calling me Bro': 'Не называй меня «братан»', 'Call me Stud': 'Называй меня Жеребцом', 'Stop calling me Stud': 'Перестань называть меня Жеребцом', 'Call me Husband': 'Называй меня Мужем', 'Stop calling me Husband': 'Перестань называть меня Мужем', 'Talk about personal nickname': 'Поговорить о личном прозвище', "Let's spice up our interactions": 'Давай добавим остроты в наше общение', "Don't speak unless you're spoken to": 'Не говори, пока к тебе не обратятся', 'You may speak up freely again': 'Теперь снова можешь говорить свободно', 'You should start taking the pill': 'Тебе стоит начать принимать таблетки', 'You should stop taking the pill': 'Тебе стоит перестать принимать таблетки', 'Increase submissiveness': 'Повысить покорность', 'Increase dominance': 'Повысить властность', 'Increase girl attraction': 'Повысить влечение к девушкам', 'Decrease girl attraction': 'Снизить влечение к девушкам', 'Be more innocent': 'Стать невиннее', 'Be sluttier': 'Стать распутнее', 'Be more masculine': 'Стать мужественнее', 'Be more feminine': 'Стать женственнее', 'Be more stable': 'Стать уравновешеннее', 'Be more unstable': 'Стать неуравновешеннее', 'Kiss her belly': 'Поцеловать её живот', 'Caress her belly': 'Погладить её живот', 'Listen to the baby': 'Послушать ребёнка', 'Never mind': 'Неважно', 'SM porn': 'БДСМ-порно', 'Femdom porn': 'Фемдом-порно', 'Gonzo porn': 'Гонзо-порно', 'Lesbian porn': 'Лесбийское порно', 'Hire him': 'Нанять его', "Don't hire him": 'Не нанимать его', '[buy_house_text]': '[lssb_common.buy_house_caption(buy_house_text)]', 'I need to think about it': 'Мне нужно подумать', "I can't afford that": 'Мне это не по карману', 'Start charging them rent': 'Начать брать с них плату за жильё', 'Let them live rent-free': 'Разрешить им жить бесплатно', 'Leave things as they are': 'Оставить всё как есть', "She's [risk] points short of what [j.name] expects. She'll be let go on Friday, and they won't call back for a month. Send her anyway?": 'До требований к работе «[lssb_common.job_name(j.name)]» ей не хватает [risk] очков. В пятницу её уволят и месяц не будут приглашать снова. Всё равно отправить?', 'Send her anyway': 'Всё равно отправить её', 'Find her something safer': 'Найти ей что-нибудь надёжнее', "She's [risk] points short of what [j.name] expects. If she bombs she'll be let go, and they won't call back for a month. Send her anyway?": 'До требований к работе «[lssb_common.job_name(j.name)]» ей не хватает [risk] очков. Если она провалится, её уволят и месяц не будут приглашать снова. Всё равно отправить?', 'Ten percent. Standard.': 'Десять процентов. Стандартная ставка.', 'Twenty. I earn it.': 'Двадцать. Я их заслуживаю.', 'Thirty. I built this.': 'Тридцать. Всё это создал я.', 'Deny': 'Отрицать', 'Admit': 'Признать', 'Laugh': 'Рассмеяться', 'Sympathise': 'Посочувствовать', 'Play the guitar': 'Сыграть на гитаре', "Don't play the guitar": 'Не играть на гитаре', 'Accept': 'Согласиться', 'Refuse': 'Отказаться', 'Play it down': 'Не придавать значения', 'Own it': 'Признать это', 'Spend 50{image=gui/icons/icon_money.png}': 'Потратить 50{image=gui/icons/icon_money.png}', 'Spend 100{image=gui/icons/icon_money.png}': 'Потратить 100{image=gui/icons/icon_money.png}', 'Spend 200{image=gui/icons/icon_money.png}': 'Потратить 200{image=gui/icons/icon_money.png}', 'Spend 400{image=gui/icons/icon_money.png}': 'Потратить 400{image=gui/icons/icon_money.png}', 'Spend 800{image=gui/icons/icon_money.png}': 'Потратить 800{image=gui/icons/icon_money.png}', 'Spend 1600{image=gui/icons/icon_money.png}': 'Потратить 1600{image=gui/icons/icon_money.png}', 'Leave it to the girl to see him off': 'Позволить девушке прогнать его', 'Tell the guy where to get off': 'Послать парня куда подальше', 'Refuse the drink': 'Отказаться от напитка', 'Accept the drink': 'Принять напиток', 'Bribe the bouncer to get into the VIP section': 'Подкупить вышибалу, чтобы попасть в VIP-зону', 'Make fun of the fact the VIP section is so empty': 'Посмеяться над тем, насколько пуста VIP-зона', 'Say that you want to call it a night': 'Сказать, что пора заканчивать вечер', 'Ignore your tiredness and keep on going': 'Проигнорировать усталость и продолжить', 'Suggest that she try it out': 'Предложить ей попробовать', 'Dismiss the pole as sexist': 'Назвать танцы у пилона сексизмом', 'Dance to the song': 'Танцевать под песню', 'Walk off the dance-floor': 'Уйти с танцпола', 'Tell the guy off': 'Отчитать парня', 'Let it go': 'Не придавать значения', 'Compliment the girls': 'Сделать девушкам комплимент', 'Insult the girls': 'Оскорбить девушек', 'Wade in and pull the other girl off': 'Вмешаться и оттащить другую девушку', 'Let them settle it themselves': 'Позволить им разобраться самим', 'Offer her your coat': 'Предложить ей своё пальто', 'Do not offer her your coat': 'Не предлагать ей пальто', 'Punt the ball back': 'Отбить мяч обратно', 'Ignore the ball and walk on': 'Проигнорировать мяч и идти дальше', 'Recoil from the dog': 'Отшатнуться от собаки', 'Pet the dog': 'Погладить собаку', 'Admit it looks inviting for an amorous liaison': 'Признать, что место подходит для романтической встречи', 'Say it could be used for a prank': 'Сказать, что его можно использовать для розыгрыша', 'Admit that you were looking': 'Признаться, что ты смотрел', 'Make an insulting comment': 'Сделать оскорбительное замечание', 'Dismiss the guitarist as a jerk': 'Назвать гитариста придурком', 'Envy the guitarist his popularity': 'Позавидовать популярности гитариста', 'Gush over the happy families': 'Умиляться счастливым семьям', 'Shudder at the thought of being tied down with a family': 'Содрогнуться от мысли о семейных обязательствах', 'Disapprove of the topless sunbathing': 'Осудить загорание топлес', 'Applaud the topless sunbathers': 'Поддержать загорающих топлес', 'Suggest that you grab a bite to eat at the cafe': 'Предложить перекусить в кафе', 'Suggest that you just eat a hotdog': 'Предложить просто съесть хот-дог', 'Suggest that you stay and watch': 'Предложить остаться и посмотреть', 'Sneer at the players': 'Насмехаться над актёрами', 'Blow the other girl off': 'Отшить другую девушку', 'Flirt back': 'Ответить на флирт', 'Suggest moving': 'Предложить перейти в другое место', 'Fawn over the kids': 'Умиляться детям', 'Protest': 'Возразить', 'Answer seriously': 'Ответить серьёзно', 'Answer jokingly': 'Ответить шуткой', 'Offer to buy the next round': 'Предложить оплатить следующую порцию выпивки', "Tell her it's her round": 'Сказать, что теперь её очередь', 'Screw work': 'К чёрту работу', 'I should be reigning it in': 'Мне стоит сбавить обороты', 'I want junk food': 'Я хочу вредной еды', 'I hope this is all ethically sourced': 'Надеюсь, всё это произведено этично', 'Sweet, I love football': 'Класс, я люблю футбол', 'Why is it always bloody football': 'Почему всегда этот чёртов футбол?', 'Admit to buying condoms': 'Признаться в покупке презервативов', 'Claim to need the bathroom': 'Сказать, что нужно в туалет', 'Blow it off': 'Не придавать значения', 'Go back and rectify the error': 'Вернуться и исправить ошибку', 'Complain that the soup is cold': 'Пожаловаться, что суп холодный', 'Eat the soup without complaint': 'Съесть суп без жалоб', 'Put up with the waiter': 'Терпеть официанта', 'Put the waiter in his place': 'Поставить официанта на место', 'Complain about the kids': 'Пожаловаться на детей', 'Give the waiter a piece of your mind': 'Высказать официанту всё, что думаешь', 'Stand there and wait': 'Стоять и ждать', 'Offer to cover the bill': 'Предложить оплатить счёт', 'Suggest they split the bill': 'Предложить разделить счёт', "Don't mention the music": 'Не упоминать музыку', 'Complain about the music': 'Пожаловаться на музыку', 'Order something adventurous': 'Заказать что-нибудь необычное', 'Order something safe': 'Заказать что-нибудь привычное', "Make a scene to get the waiter's attention": 'Устроить сцену, чтобы привлечь внимание официанта', "Wait patiently for the waiter's attention": 'Терпеливо ждать внимания официанта', 'Eat quickly': 'Есть быстро', 'Savor your food': 'Наслаждаться едой', 'Suggest a choice of dish': 'Предложить выбрать блюдо', 'Ask [date_girl.personal_pronoun] to suggest a dish': "Попросить [lssb_common.pronoun(date_girl,'accusative')] предложить блюдо", 'Early Morning / Night': 'Раннее утро / ночь', 'Morning': 'Утро', 'Afternoon': 'День', 'Evening': 'Вечер', 'No alarm': 'Без будильника', '00:00': '00:00', '01:00': '01:00', '02:00': '02:00', '03:00': '03:00', '04:00': '04:00', '05:00': '05:00', '06:00': '06:00', '07:00': '07:00', '08:00': '08:00', '09:00': '09:00', '10:00': '10:00', '11:00': '11:00', '12:00': '12:00', '13:00': '13:00', '14:00': '14:00', '15:00': '15:00', '16:00': '16:00', '17:00': '17:00', '18:00': '18:00', '19:00': '19:00', '20:00': '20:00', '21:00': '21:00', '22:00': '22:00', '23:00': '23:00'}
    aliases = {'Называй меня Бро': 'Называй меня «братан»', 'Перестань называть меня Бро': 'Не называй меня «братан»', 'Стать стабильнее': 'Стать уравновешеннее', 'Стать нестабильнее': 'Стать неуравновешеннее', 'Назвать шест сексистским': 'Назвать танцы у пилона сексизмом', 'Отпустить ситуацию': 'Не придавать значения', 'Насмехаться над игроками': 'Насмехаться над актёрами', 'Предложить оплатить следующий раунд': 'Предложить оплатить следующую порцию выпивки', 'Предложить им разделить счёт': 'Предложить разделить счёт', 'Попросить [date_girl.personal_pronoun] предложить блюдо': "Попросить [lssb_common.pronoun(date_girl,'accusative')] предложить блюдо"}
    weekdays = {'Monday':'понедельник','Tuesday':'вторник','Wednesday':'среду',
        'Thursday':'четверг','Friday':'пятницу','Saturday':'субботу','Sunday':'воскресенье'}
    meeting_lines = {"Let's meet up tonight.":'Давай встретимся сегодня вечером.',
        "Let's meet up this afternoon.":'Давай встретимся сегодня днём.',
        "Let's meet up tomorrow night.":'Давай встретимся завтра вечером.',
        "Let's meet up tomorrow afternoon.":'Давай встретимся завтра днём.'}
    for _day,_ru_day in weekdays.items():
        for _period,_ru_period in (('evening','вечером'),('afternoon','днём')):
            meeting_lines["Let's meet up "+_day+' '+_period+'.']='Давай встретимся в '+_ru_day+' '+_ru_period+'.'
    def sentence(value):
        return meeting_lines.get(value,engine.translation.translate_string(value,'russian'))
    def buy_house_caption(value):
        prefix="It's a deal (-"
        suffix='{image=gui/icons/icon_money.png})'
        if value.startswith(prefix) and value.endswith(suffix):
            number=value[len(prefix):-len(suffix)]
            if number.isdigit():return 'Договорились (-'+number+suffix
        return value
    def job_name(value):
        return engine.translation.translate_string(value,'russian')
    def caption(value):
        if engine.game.preferences.language != 'russian':return value
        node=engine.game.script.namemap.get(engine.game.context().current)
        filename=getattr(node,'filename','').replace('\\','/').split('/game/')[-1].removeprefix('game/')
        if filename.startswith(('ac/','ch/mc/','da/','cl/labels_job.rpy','ch/gen/')):
            if filename=='ch/gen/events.rpy':
                value=buy_house_caption(value)
            if filename=='ac/date.rpy':
                if value in ('Now','Today','Tomorrow'):return {'Now':'Сейчас','Today':'Сегодня','Tomorrow':'Завтра'}[value]
                if value.startswith('Next ') and value[5:] in weekdays:return 'В ближайший '+weekdays[value[5:]] if value[5:] in ('Monday','Tuesday','Thursday') else 'В ближайшую '+weekdays[value[5:]] if value[5:] in ('Wednesday','Friday','Saturday') else 'В ближайшее '+weekdays[value[5:]]
            return strings.get(value,aliases.get(value,engine.translation.translate_string(value,'russian')))
        return store.lssb_shiori.caption(value)
    def hour_suffix(value):
        number = abs(int(value))
        if 11 <= number % 100 <= 14:return 'ов'
        if number % 10 == 1:return ''
        if number % 10 in (2,3,4):return 'а'
        return 'ов'
    def pronoun(person,case):
        masculine = person.is_male
        return {'subject':('он','она'),'possessive':('его','её'),
            'dative':('ему','ей'),'accusative':('его','её')}[case][0 if masculine else 1]
    def hero_name():
        who = engine.exports.last_say().who
        speaker = who.name.lower().replace('_name','') if who and hasattr(who,'name') else None
        helper = getattr(store,'lssb_'+speaker,None) if speaker else None
        if helper is not None and hasattr(helper,'hero_name'):return helper.hero_name()
        return store.hero.name
    def enter():
        if variant not in store.config.variants:store.config.variants.insert(0,variant)
    def leave():
        if variant in store.config.variants:store.config.variants.remove(variant)

init 1060 python:
    config.language_callbacks['russian'].append(lssb_common.enter)
    for _lssb_common_language in set(renpy.known_languages()) | {None}:
        if _lssb_common_language != 'russian':config.language_callbacks[_lssb_common_language].append(lssb_common.leave)

screen choice(items):
    variant 'lssb_common_ru'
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
                    textbutton lssb_common.caption(i.caption) action (None if refused_act.refused_now(refuse[0]) else Function(refused_act.refuse, refuse[0]))
                else:
                    textbutton lssb_common.caption(i.caption) action i.action
            if can_leave:
                textbutton _("Stop") action Function(SceneExit.leave)
