# Text the game builds in Python or reads from data tables (game 26.12): notifications, the band screens,
# names of venues, festivals and the like. A shown piece is looked up whole, then against the templates.
init 1189 python in lssb_u2612:
    import re
    import renpy as engine
    import store
    _constant = True
    strings = {
        "up front for a new record": "вперёд за новый альбом",
        "up front for a new record.": "вперёд за новый альбом.",
        "1 day": "1 день",
        "blindfolded": "с повязкой на глазах",
        "gagged": "с кляпом во рту",
        "Lactation procedure": "Процедура лактации",
        "No room for another talk subject: more Knowledge needed": "Новую тему уже не запомнить: нужно больше знаний",
        "No energy to gain from it now": "Сейчас это не прибавит энергии",
        "Right. The landlord wants his money's worth.": "Ясно. Хозяин хочет получить всё, что ему причитается.",
        "public kissing": "поцелуи на людях",
        "public ass slapping": "шлепки по попе на людях",
        "public groping": "лапанье на людях",
        "being naked in public": "нагота на людях",
        "sex in public": "секс на людях",
        "Through the night": "По ходу ночи",
        "Did you feel that?? That was me!!": "Почувствовала?? Это был я!!",
        "Thinking about you.": "Думаю о тебе.",
        "Surprise ;)": "Сюрприз ;)",
        "I took it out. Not today.": "Я его вынула. Не сегодня.",
        "mmh... you woke me up": "мм... разбудил",
        "not complaining though": "но я не жалуюсь",
        "I was ASLEEP!!": "Я СПАЛА!!",
        "Are you serious?? I'm not alone right now": "Серьёзно?? Я сейчас не одна",
        "I swear to god": "Богом клянусь",
        "Turn it off.": "Выключить. Немедленно.",
        "We'll talk about this later.": "Мы ещё об этом поговорим.",
        "omg there are people here!!": "боже, тут же люди!!",
        "I had to pretend I dropped something": "Пришлось сделать вид, что я что-то уронила",
        "I almost made a noise in front of everyone": "Я чуть не застонала при всех",
        "Do it again ;)": "Ещё разочек ;)",
        "Not here. Please.": "Только не здесь. Пожалуйста.",
        "Wow. Couldn't wait, huh?": "Ого. Совсем не терпелось, да?",
        "...ok it's working. Shut up.": "...ладно, работает. Ни слова.",
        "Who said you could do that?": "Кто это разрешил?",
        "Is that you?? :$": "Это ты?? :$",
        "it's... really nice": "это... очень приятно",
        "Mmm, hello to you too ;)": "М-м-м, и от меня привет ;)",
        "You'd better be coming over later": "Жду потом у себя, и без отговорок",
        "Got your text. And the other thing.": "Сообщение дошло. И кое-что ещё тоже.",
        "Buy a boat": "Купить лодку",
        "Go fishing": "Порыбачить",
        "TV guide": "Телепрограмма",
        "Tells which show is on the TV today, and when.": "Подскажет, какая передача сегодня идёт по телевизору и во сколько.",
        "Anti-lactation pill": "Таблетка против лактации",
        "Keeps the milk from coming in until the birth": "Не даёт молоку прийти до родов",
        "Keeps her milk from coming in until the birth": "Не даёт молоку прийти до родов",
        "Lactation pill": "Таблетка для лактации",
        "Brings the milk in for a week, pregnant or not": "Вызывает прилив молока на неделю, даже без беременности",
        "Brings her milk in for a week, pregnant or not": "Вызывает прилив молока на неделю, даже без беременности",
        "Anti-lactation pill for Lexi": "Таблетка против лактации (Лекси)",
        "Keeps Lexi's milk from coming in until the birth": "Не даёт молоку Лекси прийти до родов",
        "Lactation pill for Lexi": "Таблетка для лактации (Лекси)",
        "Brings Lexi's milk in for a week, pregnant or not": "Вызывает у Лекси прилив молока на неделю, даже без беременности",
        "Coffee maker": "Кофеварка",
        "Espresso machine": "Эспрессо-машина",
        "Barista machine": "Профессиональная кофемашина",
        "Check the TV guide": "Посмотреть телепрограмму",
        "A vibrator worn under the clothes, with the remote in your pocket": "Вибратор, который носят под одеждой, а пульт лежит у тебя в кармане",
        "Service due in": "До техобслуживания",
        "White tank top and blue skirt": "Белая майка и синяя юбка",
        "Red half top and black skirt": "Красный короткий топ и чёрная юбка",
        "Black jacket and black pants": "Чёрная куртка и чёрные брюки",
        "Blue sweater and black pants": "Синий свитер и чёрные брюки",
        "Black jacket and camo pants": "Чёрная куртка и камуфляжные штаны",
        "Polka dot dress": "Платье в горошек",
        "Black tube top and mini skirt": "Чёрный топ-бандо и мини-юбка",
        "Black tube top and shorts": "Чёрный топ-бандо и шорты",
        "Blue jacket and black pants": "Синяя куртка и чёрные брюки",
        "Tight sports top and black tights": "Облегающий спортивный топ и чёрные лосины",
        "Black sports top and black tights": "Чёрный спортивный топ и чёрные лосины",
        "Sweatshirt and sweatpants": "Толстовка и спортивные штаны",
        "Striped workout top and sweatpants": "Полосатая спортивная футболка и спортивные штаны",
        "Blue bikini": "Синее бикини",
        "Red and blue bikini": "Красно-синее бикини",
        "Blue and black swimsuit": "Сине-чёрный купальник",
        "Wedding dress": "Свадебное платье",
        "the popcorn girl": "девушка с попкорном",
        "The van needs servicing.": "Фургону пора на техобслуживание.",
        "Everyday clothes": "Повседневная одежда",
        "Workout clothes": "Спортивная одежда",
        "Wedding outfit": "Свадебный наряд",
        "MAX": "МАКС",
        "Buzz the vibrator": "Включить вибратор",
        "Water park": "Аквапарк",
        "Her wearing a strap-on": "Она со страпоном",
        "Low libido": "Низкое либидо",
        "Kart Racing": "Картинг",
        "Visit the clinic": "Зайти в клинику",
        "Deep Sleep": "Крепкий сон",
        "Energy Drinker": "Энергетики впрок",
        "Peak Condition": "Пик формы",
        "Fast Learner": "Быстрая обучаемость",
        "Quick Study": "Всё на лету",
        "Smooth Talker": "Обходительность",
        "Silver Tongue": "Подвешенный язык",
        "Easily Forgiven": "Всё прощается",
        "wearing a remote vibrator": "ношение вибратора с пультом",
        "American Idle": "Американский бездельник",
        "A teenager belts out a power ballad so loud that the judges' hair moves, and they send her straight through.": "Юная конкурсантка выдаёт пауэр-балладу так громко, что у судей шевелятся волосы, и её сразу пропускают дальше.",
        "A guy plays a song on a kazoo so seriously that one judge says yes just to find out what he'll do next.": "Парень исполняет песню на казу с таким серьёзным видом, что один из судей говорит «да», лишь бы узнать, что он выкинет дальше.",
        "The judge who wears sunglasses indoors says pitchy, the only word I've ever heard come out of his mouth.": "Судья, который не снимает тёмные очки в помещении, говорит «мимо нот». Ничего другого при мне он ещё ни разу не сказал.",
        "Last year's winner is back as a guest star, and nobody remembers his name, not even the host reading it off the card.": "Прошлогодний победитель вернулся как приглашённая звезда, и никто не помнит, как его зовут, даже ведущий, который читает имя по карточке.",
        "Entertainment Last Night": "Вчерашние развлечения",
        "The hosts gasp at a celebrity breakup that happened two weeks ago, then gasp at it all over again after the break.": "Ведущие ахают над разрывом звёздной пары, случившимся две недели назад, а после рекламы ахают над ним ещё раз.",
        "Exclusive report: an actor has been spotted at a coffee shop, drinking coffee, and a panel of experts is here to tell us what it means.": "Эксклюзивный репортаж: актёра заметили в кофейне за чашкой кофе, и целая коллегия экспертов готова объяснить нам, что это значит.",
        "A reality star announces a brand new reality show about being a reality star, and I can almost hear the TV sigh.": "Звезда реалити-шоу объявляет о запуске нового реалити-шоу о том, каково быть звездой реалити-шоу, и я почти слышу, как вздыхает телевизор.",
        "The ten best trailers of the week turn out to be eight trailers for the same superhero and two for his cousin.": "Десять лучших трейлеров недели — это, как выясняется, восемь трейлеров про одного и того же супергероя и два про его кузена.",
        "Have You Tried Rebooting?": "А перезагрузить пробовали?",
        "A tech expert explains the cloud by pointing at an actual cloud, and the whole audience nods like it makes sense.": "Технический эксперт объясняет, что такое облако, показывая на настоящее облако, и весь зал кивает, будто так и надо.",
        "This week's episode teaches you to pick a password that isn't password, which would go down better if the host's weren't password1.": "Сегодня нас учат придумывать пароль, отличный от «password». Звучало бы убедительнее, не будь у самого ведущего пароль «password1».",
        "A hacker in a hoodie types like his life depends on it in a dark room, and after all that drama, he's only updating his antivirus.": "Хакер в худи стучит по клавишам в тёмной комнате так, будто от этого зависит его жизнь, и после всей этой драмы он, оказывается, просто обновляет антивирус.",
        "The call-in segment is full of grandpas asking where the internet went, and every single answer is the router.": "В студию один за другим звонят дедушки и спрашивают, куда делся интернет, и ответ каждый раз один: дело в роутере.",
        "Hell's Kitchenette": "Адская кухонька",
        "A chef screams at a man about his risotto for twelve whole minutes, until somebody points out that he's the delivery guy.": "Шеф-повар целых двенадцать минут орёт на мужчину из-за ризотто, пока кто-то не подсказывает, что это курьер.",
        "The judge spits out a scallop and calls it emotionally raw, which is a fancy way of saying it's still raw.": "Судья выплёвывает гребешок и называет его эмоционально сырым. Это такой изысканный способ сказать, что он просто сырой.",
        "Two contestants fight over the last egg like their lives depend on it, and the host stands back and lets them, because that's what the ratings want.": "Двое участников дерутся за последнее яйцо так, будто от него зависит их жизнь, а ведущий стоит в сторонке и не вмешивается, потому что этого требуют рейтинги.",
        "The winner walks away with a set of knives and a lifetime ban from the building, and I can't tell which one he's happier about.": "Победитель уходит с набором ножей и пожизненным запретом входить в это здание, и я не могу понять, чему он рад больше.",
        "Loan Shark Tank": "Акулы микрозаймов",
        "Every investor is out before the poor guy has even finished saying his name.": "Все инвесторы отказываются раньше, чем бедняга успевает договорить своё имя.",
        "A woman asks for a million dollars for a company that only sells left socks, and the sad part is that I kind of want a pair.": "Женщина просит миллион долларов на компанию, которая продаёт только левые носки, и самое печальное, что мне даже хочется такую пару.",
        "One shark asks about the margins, and the founder, who thinks he means pizza, takes it very personally.": "Одна из акул спрашивает про маржу, а основатель, решив, что речь о «Маргарите», принимает это очень близко к сердцу.",
        "Meet the Mess": "Встреча с бардаком",
        "Two senators shout over each other for an entire hour, and the subtitles give up long before I do.": "Два сенатора битый час перекрикивают друг друга, и субтитры сдаются задолго до меня.",
        "Tonight's big debate is about the budget, and judging by the shouting, nobody in the room has ever seen one.": "Главные дебаты вечера посвящены бюджету, и, судя по крикам, никто из присутствующих его ни разу в глаза не видел.",
        "The mayor promises to fix the potholes by summer, right over footage of him making the exact same promise six summers ago.": "Мэр обещает залатать все ямы на дорогах к лету, и всё это поверх кадров, где он шесть лет назад даёт точно такое же обещание.",
        "No Refunds": "Возврату не подлежит",
        "Tonight's episode promises five-star hotels on a budget, and the first one turns out to be a tent.": "Сегодня нам обещают пятизвёздочные отели по скромной цене, и первый же оказывается палаткой.",
        "The host gets lost on camera and refuses to ask for directions, so the episode ends with him in a different country.": "Ведущий теряется прямо в кадре и наотрез отказывается спрашивать дорогу, так что выпуск заканчивается уже в другой стране.",
        "A local guide shares an ancient secret with the camera: the restaurant right next to the monument is a total rip-off.": "Местный гид делится с камерой древней тайной: ресторан рядом с памятником — чистая обдираловка.",
        "Okra's Book Club": "Книжный клуб Окры",
        "Everybody in the audience gets a free copy of the novel, and the room goes dead silent the moment the host tells them they have to read it.": "Каждому зрителю в студии дарят по экземпляру романа, и, как только ведущая говорит, что его придётся прочитать, наступает гробовая тишина.",
        "A guest author reads the first sentence of her book out loud for five minutes, and she still hasn't reached the period.": "Приглашённая писательница уже пять минут читает вслух первое предложение своей книги и до сих пор не добралась до точки.",
        "The panel argues over whether the ending is happy or sad until the author steps in to explain that it's about tax law.": "Участники спорят, счастливый в книге конец или грустный, пока не вмешивается автор и не объясняет, что она о налоговом праве.",
        "Pardon My Interruption": "Простите, что перебиваю",
        "Two former quarterbacks argue about a game that hasn't even been played yet, and both of them are dead sure they're right.": "Два бывших квотербека спорят о матче, который ещё даже не сыграли, и каждый железно уверен в своей правоте.",
        "A coach swears his team gave a hundred and ten percent tonight, and somewhere a math teacher sheds a single tear.": "Тренер клянётся, что его команда сегодня выложилась на сто десять процентов, и где-то учитель математики роняет скупую слезу.",
        "They show the same fumble in slow motion from eleven different angles, and somehow it looks worse every single time.": "Одну и ту же потерю мяча показывают в замедленной съёмке с одиннадцати ракурсов, и с каждым разом она почему-то выглядит всё хуже.",
        "Breaking news: a player sneezed during practice, and the panel needs the whole hour to work out what it means for the season.": "Срочная новость: игрок чихнул на тренировке, и экспертам нужен целый час, чтобы разобраться, чем это грозит сезону.",
        "Project Run Away": "Проект Побег",
        "A designer makes a whole gown out of shower curtains, and the judges call it brave, which in fashion is the worst thing they can say.": "Дизайнер шьёт вечернее платье целиком из занавесок для душа, и судьи называют его смелым, а в мире моды ничего страшнее сказать нельзя.",
        "The models have to strut in heels across a sandy beach, and by the first commercial break, two of them are missing.": "Моделям приходится дефилировать на каблуках по песчаному пляжу, и к первой рекламной паузе двух уже недосчитались.",
        "A judge says the dress is giving, but never says what it's giving, and the designer bursts into tears anyway.": "Судья говорит, что платье «даёт», но так и не уточняет, что именно, а дизайнер всё равно заливается слезами.",
        "Sex and the Suburbs": "Секс в большом пригороде",
        "Tonight's question is whether it counts as cheating if it's the pool guy's twin, and they argue about it for twenty minutes straight without settling it.": "Вопрос вечера: считается ли изменой, если это был близнец чистильщика бассейнов? Они спорят об этом двадцать минут без передышки, но так ни к чему и не приходят.",
        "The narrator types I couldn't help but wonder on her laptop again, after six seasons of wondering.": "Рассказчица снова печатает на ноутбуке «и я невольно задумалась», хотя задумывается уже шесть сезонов подряд.",
        "This week's toy review is three women, one buzzing thing and so much laughing that they barely get to the review.": "Обзор игрушки на этой неделе — это три женщины, одна жужжащая штуковина и столько хохота, что до самого обзора дело почти не доходит.",
        "TableFlop": "Настольный провал",
        "A Warmage wizard gets dissolved by a grey ooze while his friends stand around, wondering how they're supposed to save him.": "Серая слизь растворяет боевого мага, а его друзья стоят вокруг и гадают, как же его спасать.",
        "A streamer rage quits a puzzle game made for toddlers, live, in front of forty thousand people, and I feel every second of his pain.": "Стример в бешенстве бросает головоломку для малышей в прямом эфире, на глазах у сорока тысяч человек, и я чувствую каждую секунду его боли.",
        "The party spends the whole session having a picnic right in front of the dungeon, and it might be the best session they've ever had.": "Отряд всю сессию устраивает пикник прямо перед входом в подземелье, и, возможно, это лучшая сессия в их жизни.",
        "The dungeon master spends twenty minutes describing a single door in loving detail, so the players set it on fire.": "Мастер подземелий двадцать минут с любовью описывает одну-единственную дверь, поэтому игроки её поджигают.",
        "Somebody rolls a natural one and their wizard falls down the tavern stairs, and the whole table cheers like they've won the lottery.": "У кого-то выпадает натуральная единица, его волшебник летит с лестницы в таверне, и весь стол ликует, будто выиграл в лотерею.",
        "The Bachelor's Degree": "Дипломированный холостяк",
        "A girl doesn't get a rose and gets sent home in a limo, which is the most comfortable way to lose I've ever seen.": "Девушке не достаётся роза, и её отправляют домой на лимузине. Это самый комфортный проигрыш на моей памяти.",
        "Tonight's group date has everyone wrestling in pudding, and I'm pretty sure the romance left the building before the pudding came out.": "На сегодняшнем групповом свидании все борются в пудинге, и, по-моему, романтика покинула здание ещё до того, как этот пудинг вынесли.",
        "She swears she's not here to make friends, in a house where there's nothing else to do but make friends.": "Она клянётся, что пришла не друзей заводить, и это в доме, где больше нечем заняться, кроме как заводить друзей.",
        "The Jerry Sprinkler Show": "Шоу Джерри Спринклера",
        "The host opens the envelope, and the man is NOT the father. He looks relieved, and for some reason, so does the dog.": "Ведущий вскрывает конверт, и мужчина НЕ отец. На его лице облегчение, и у собаки почему-то тоже.",
        "The host wraps up with a heartfelt speech about family while, right behind him, somebody is still throwing a shoe.": "Ведущий завершает выпуск проникновенной речью о семье, а прямо у него за спиной кто-то всё ещё швыряется ботинком.",
        "The Twilight Doze": "Сумеречная дрёма",
        "A woman dreams she forgot to study for a test, wakes up in a cold sweat, and remembers she's forty and has a test today.": "Женщине снится, что она забыла подготовиться к экзамену. Она просыпается в холодном поту и вспоминает, что ей сорок и экзамен сегодня.",
        "A man finds a door in his house that wasn't there yesterday, opens it onto his own kitchen, and makes himself a sandwich.": "Мужчина находит у себя дома дверь, которой вчера не было, открывает её, попадает на собственную кухню и делает себе бутерброд.",
        "Volunteer at the soup kitchen": "Помочь в благотворительной столовой",
        "Walk the shelter dogs": "Выгулять собак из приюта",
        "Hand out food": "Раздать еду",
        "Give money to a homeless person": "Подать бездомному",
        "Donate to the church": "Пожертвовать церкви",
        "Get the lactation procedure": "Пройти процедуру лактации",
        "Shortcut hints": "Подсказки клавиш",
        "Show the keyboard shortcuts on the action and location buttons": "Показывать горячие клавиши на кнопках действий и мест",
        "Follow mouse: the city map scrolls toward the pointer.\nEdge scroll: the city map scrolls while the pointer is at an edge of the screen.\nClick and drag: the city map only moves when you drag it.": "За курсором: карта города прокручивается вслед за указателем.\nУ края экрана: карта города прокручивается, пока указатель находится у края экрана.\nПеретаскивание: карта города движется, только когда её тянут мышью.",
        "Map scrolling": "Прокрутка карты",
        "Follow mouse": "За курсором",
        "Edge scroll": "У края экрана",
        "Click and drag": "Перетаскивание",
        "Zoom the map": "Масштаб карты",
    }
    # (English piece with numbered holes, Russian). A hole takes any text; its value is translated on its own.
    # {0:gen} and the like: the case of a cast name.
    templates = [
        ("Talk subjects known: {0d} of {1d} (more with Knowledge)", "Освоено тем: {0} из {1} (больше — с ростом знаний)"),
        ("The studio wants {0d} up front for a new record.", "За новый альбом студия просит {0} вперёд."),
        ("The van needs a service within {0} days.", "Фургону нужно техобслуживание в ближайшие {0} дн."),
        ("The {0} will buy my old {1} for {2d}$.", "За моё старьё ({1}) {0} даст {2}$."),
        ("+ {0}{1} up front for a new record", "+ {0}{1} вперёд за новый альбом"),
        ("{0}'s frustration has awakened", "{0}: пробудилась неудовлетворённость"),
        ("I don't know {0}'s sizes yet.", "{0}: размеры мне пока неизвестны."),
        ("Talk subjects known: {0d} of {1d}", "Освоено тем: {0} из {1}"),
        ("My new {0} will only cost {1d}", "Новая покупка ({0}) обойдётся всего в {1}$"),
        ("{0}: twice a day now", "{0}: теперь дважды в день"),
        ("Whatever {0} likes", "{0}: как ей больше нравится"),
        ("{0d} readiness", "{0} готовности"),
        ("Released: {0}", "Релиз: {0}"),
        ("{0}'s funeral", "{0}: похороны"),
        ("{0d} earned", "заработано: {0}"),
        ("{0d} times", "{0}"),
        ("{0d} x {1d} cm", "{0} × {1} см"),
        ("{0d} x {1d} in", "{0} × {1} дюйм."),
        ("{0d} days", "{0} дн."),
        ("{0} ({1d}%)", "{0} ({1}%)"),
        ("{0} - {1d}", "{0} — {1}"),
        ("{0} {1d}%", "{0} {1}%"),
    ]

    def compiled(english):
        out, last = "", 0
        for hit in re.finditer(r"\{(\d+)(d?)\}", english):
            out += re.escape(english[last:hit.start()]) + "(?P<h%s>%s)" % (hit.group(1), r"[-+]?\d[\d,.]*" if hit.group(2) else ".+?")
            last = hit.end()
        return re.compile(out + re.escape(english[last:]))

    patterns = [(compiled(english), russian) for english, russian in templates]
    missed = set()

    low = {}

    def lowered(text):
        # The shops write the names of the traded things in small letters: "old bike, laptop and tv".
        if not low:
            for english, russian in engine.game.script.translator.strings["russian"].translations.items():
                if len(english) < 48:
                    low.setdefault(english.lower(), russian[:1].lower() + russian[1:])
        if text in low:
            return low[text]
        parts = re.split(r", | and ", text)
        return ", ".join(low.get(part, part) for part in parts) if len(parts) > 1 else text

    def value(text, form=None):
        if form and store._lssb_person_name(text) != text:
            return store.lssb_dlc.case(text, form)
        shown = piece(text)
        if shown == text:
            shown = store.lssb_dlc.text(text)
        return lowered(text) if shown == text and text.islower() else shown

    def piece(text):
        key = text.strip()
        if len(key) < 3 or not re.search("[A-Za-z]{2}", key):
            return text
        if key in missed:
            return text
        found = strings.get(key)
        if found is None:
            for pattern, russian in patterns:
                hit = pattern.fullmatch(key)
                if hit:
                    found = re.sub(r"\{(\d+)(?::(\w+))?\}", lambda m: value(hit.group("h" + m.group(1)), m.group(2)), russian)
                    break
        if found is None:
            if len(missed) > 4000:
                missed.clear()
            missed.add(key)
            return text
        return text.replace(key, found)

    previous_replace_text = store.config.replace_text

    def replace_text(text):
        # Before the older filters: they change single English words, and the lookup needs the piece as the game made it.
        if engine.game.preferences.language == "russian" and isinstance(text, str):
            shown = piece(text)
            if shown != text:
                return shown
        return text if previous_replace_text is None else previous_replace_text(text)

init 1190 python:
    config.replace_text = lssb_u2612.replace_text
