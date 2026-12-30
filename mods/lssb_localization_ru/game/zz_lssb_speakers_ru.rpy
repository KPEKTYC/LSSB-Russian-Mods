# Literal speaker labels on Russian dialogue lines only. A string table would also
# rewrite any on-screen text equal to the label, such as a player who is named Jeff.
# Runs after the review modules, whose guards compare the original speaker.
init 1180 python in lssb_speakers:
    import re
    import renpy as engine
    import store
    _constant = True
    names = {
        "Priest": "Священник", "Coworker": "Коллега", "Michaels": "Майклс", "Майклз": "Майклс",
        "Detective": "Детектив", "Shady guy": "Подозрительный тип", "Investigator": "Следователь",
        "Mr Blank": "Мистер Бланк", "Ray": "Рэй", "Guy": "Парень", "Girl": "Девушка",
        "Female fan": "Поклонница", "Male fan": "Поклонник", "Gwendoline": "Гвендолин",
        "Shop owner": "Владелец магазина", "Another Kid": "Другой мальчишка",
        "Handsome man": "Красавчик", "Vincent": "Винсент", "Edna": "Эдна",
        "Bear Chan": "Медведица-тян", "Manager": "Менеджер", "Judge": "Судья", "Gianna": "Джанна",
        "Inspector": "Инспектор", "Jeff": "Джефф", "Old pervert": "Старый извращенец",
        "Bather": "Отдыхающий", "Dylan": "Дилан", "Gwen": "Гвен", "Random Man": "Незнакомец",
        "Mrs White": "Миссис Уайт",
        # Added in game 26.10.0.
        "Passer-by": "Прохожий", "Passerby": "Прохожий", "Woman": "Женщина", "Doctor": "Врач",
        "Man": "Мужчина", "Crowd": "Толпа", "Driver": "Водитель", "Bar crowd": "Посетители бара",
        "Cyclist": "Велосипедист", "Receptionist": "Администратор", "Passenger": "Пассажир",
        "Pedestrian": "Пешеход", "Kitchen guy": "Парень с кухни", "Phone guy": "Голос в трубке",
        "Woman at the window": "Женщина у окна", "Bus stop guy": "Парень на остановке",
        "Bus stop woman": "Женщина на остановке", "Drunk guy": "Пьяный парень", "Old woman": "Старушка",
        "Old man": "Старик", "Stranger": "Незнакомец", "Director": "Режиссёр", "Guy at the back": "Парень сзади",
        "Guy in the crowd": "Парень из толпы", "Woman at the bus stop": "Женщина на остановке",
        "Man at the bus stop": "Мужчина на остановке", "Woman in the crowd": "Женщина из толпы",
        "Kitchen porter": "Посудомойщик", "Girl in the crowd": "Девушка из толпы", "Officer": "Полицейский",
        # Added for the DLC (For A Few Waifus More, For A Fistful Of Waifu, BreeMC).
        "Father McGuire": "Отец Макгуайр", "Customer": "Клиент", "DJ": "Диджей", "Pornstar": "Порноактёр",
        "Drunk": "Пьяный", "Patron": "Посетитель", "Patron 1": "Первый посетитель", "Patron 2": "Второй посетитель",
        "Bear": "Медведь", "Nurse": "Медсестра", "Dog owner": "Хозяин собаки", "Newsreader": "Ведущий новостей",
        "bartender": "Бармен", "Mugger": "Грабитель", "Metallikea Guy": "Парень из Metallikea", "Security": "Охранник",
        "Organiser": "Организатор", "Elf": "Эльф", "Barman": "Бармен", "Staff member": "Сотрудник",
        "Punter": "Клиент", "Bartender": "Бармен", "Waitress": "Официантка", "Employee 1": "Первый сотрудник",
        "Employee 2": "Второй сотрудник", "Employee 3": "Третий сотрудник", "Old Woman": "Старушка", "Old Man": "Старик",
        "Barkeeper": "Бармен", "[hero.name] & Shawn": "[hero.name] и Шон", "Shelter staff": "Сотрудник приюта", "Josie": "Джози",
        "Neighbour": "Соседка", "Anna and Kat": "Анна и Кэт", "Emma and Kat": "Эмма и Кэт", "fan1": "Первый поклонник",
        "fan2": "Второй поклонник", "Random guy": "Незнакомец", "Elderly": "Пожилая дама", "Mrs. Chen": "Миссис Чен",
        "Some guy": "Какой-то парень", "Other guy": "Другой парень", "Alan": "Алан", "Crystal": "Кристал",
        "Unknown caller": "Неизвестный номер", "Sgt Foglio": "Сержант Фольо", "Hector": "Гектор", "Adam": "Адам",
        "Riley": "Райли", "Kid": "Мальчишка", "Lily": "Лили", "guest1": "Первый гость",
        "guest2": "Второй гость", "guest3": "Третий гость", "Arthur": "Артур", "Cherie, Claire & Kiara": "Шери, Клэр и Киара",
        "Claire, Cherie & Kiara": "Клэр, Шери и Киара", "Donnie": "Донни", "Salesman": "Продавец", "Loud guy": "Громкий тип",
        "Bollock": "Боллок", "Waiter": "Официант", "Doorman": "Охранник", "MC": "Ведущий",
        "Policeman": "Полицейский", "News anchor": "Ведущий новостей",
        # Added for game 26.11.
        "Fan": "Поклонник", "Voice": "Голос", "Nick": "Ник", "Lavish": "Лавиш",
        "Crime Boss": "Криминальный босс", "[bree.name]'s dad": "Отец [bree.name]", "[kylie.name]'s mom": "Мама [kylie.name]",
        # Added for game 26.12.
        "Seller": "Продавец", "First guy": "Первый парень", "Second guy": "Второй парень", "Third guy": "Третий парень",
        "Front desk": "Администратор",
    }
    renamed = 0

    def rename(node):
        global renamed
        who = getattr(node, "who", None)
        if isinstance(who, str) and who[:1] == '"' and who[1:-1] in names:
            node.who = '"' + names[who[1:-1]] + '"'
            renamed += 1

    for (_identifier, _language), _node in engine.game.script.translator.language_translates.items():
        if _language == "russian":
            rename(_node)
            for _child in getattr(_node, "block", None) or ():
                rename(_child)

    # Default names only, on Russian screens. A name the player gave their own hero
    # stays exactly as typed, even when it matches a character's.
    persons = {
        "Aletta": "Алетта", "Alexis": "Алексис", "Amy": "Эми", "Angela": "Анджела", "Anna": "Анна",
        "Audrey": "Одри", "Ayesha": "Айша", "Bree": "Бри", "Camila": "Камила", "Cassidy": "Кэссиди",
        "Cherie": "Шери", "Claire": "Клэр", "Danny": "Дэнни", "Dwayne": "Дуэйн", "Emma": "Эмма",
        "Hanna": "Ханна", "Harmony": "Хармони", "Jack": "Джек", "Kat": "Кэт", "Kiara": "Киара",
        "Kleio": "Клео", "Kylie": "Кайли", "Lavish": "Лавиш", "Lexi": "Лекси", "Master": "Мастер",
        "Mike": "Майк", "Minami": "Минами", "Morgan": "Морган", "Natalie": "Натали", "Palla": "Палла", "Reona": "Реона",
        "Ryan": "Райан", "Samantha": "Саманта", "Sasha": "Саша", "Scottie": "Скотти", "Shawn": "Шон",
        "Shiori": "Сиори", "Victor": "Виктор", "Violaine": "Виолен",
        "Applebaum": "Эпплбаум", "Cheese": "Чиз", "Foglio": "Фольо", "Jackson": "Джексон", "Yaga": "Яга",
    }

    def person_name(value):
        if engine.game.preferences.language != "russian" or not isinstance(value, str):
            return value
        hero = getattr(store, "hero", None)
        if hero is not None and value in (getattr(hero, "name", None), getattr(hero, "family_name", None)):
            return value
        return persons.get(value, value)

    store._lssb_person_name = person_name

    # Phone chats pick the avatar as "sayicon <shown name>", and the shown name is now Russian.
    for _english, _russian in persons.items():
        if engine.exports.has_image("sayicon " + _english.lower()) and not engine.exports.has_image("sayicon " + _russian.lower()):
            engine.exports.image("sayicon " + _russian.lower(), "sayicon " + _english.lower())

    # A heroine's name box reads her live name, which no dialogue line carries.
    _native_prefix_suffix = getattr(engine.character.ADVCharacter, "prefix_suffix", None)
    # The engine keeps our wrappers when Ren'Py reloads itself: take the native function out of them.
    _native_prefix_suffix = getattr(_native_prefix_suffix, "lssb_native", _native_prefix_suffix)
    if _native_prefix_suffix:
        def _prefix_suffix(self, thing, prefix, body, suffix):
            return _native_prefix_suffix(self, thing, prefix, person_name(body) if thing == "who" else body, suffix)
        _prefix_suffix.lssb_native = _native_prefix_suffix
        engine.character.ADVCharacter.prefix_suffix = _prefix_suffix

    # "[bree.name]" and 26.10.0's "[bree.callname]" in translated lines.
    # An item's name stays as it is: "Cheese" is also a surname.
    def _person_field(value, owner):
        return person_name(value) if hasattr(owner, "family_name") else value

    store._lssb_person_field = _person_field
    _name_field = re.compile(r"(?<!\[)\[([A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*)\.(name|family_name|callname)(?=[!:\]])")
    _native_interpolate = getattr(engine.substitutions.interpolate, "lssb_native", engine.substitutions.interpolate)

    # Interpolation evaluates each field as an expression, so the field is rewritten into one.
    def _interpolate(s, scope):
        if ".name" in s or ".family_name" in s or ".callname" in s:
            if engine.config.interpolate_exprs and engine.game.preferences.language == "russian":
                s = _name_field.sub(r"[_lssb_person_field(\1.\2, \1)", s)
        return _native_interpolate(s, scope)

    _interpolate.lssb_native = _native_interpolate
    engine.substitutions.interpolate = _interpolate
