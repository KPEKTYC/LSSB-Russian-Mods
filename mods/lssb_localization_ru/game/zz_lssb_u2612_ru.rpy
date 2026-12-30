# Game 26.12: the "Interest - ..." notifications and the TV guide. The guide's cells are single English words that
# mean something else in other places ("Show" is a settings button, "Books" a kind of gift), so they are translated
# only while the guide is open.
init 1191 python in lssb_u2612_guide:
    import renpy as engine
    import store

    _constant = True
    cells = {
        "Hours": "Время", "Topic": "Тема", "Show": "Передача", "Progression": "Прогресс", "TV guide": "Телепрограмма",
        "Books": "Книги", "Computers": "Компьютеры", "Dreams": "Мечты", "Fashion": "Мода", "Food": "Еда", "Games": "Игры",
        "Love": "Любовь", "Music": "Музыка", "People": "Люди", "Politics": "Политика", "Sex": "Секс", "Sports": "Спорт",
        "Travels": "Путешествия", "Tv": "Телевидение", "TV": "Телевидение", "Work": "Работа", "Yourself": "О себе", "Birthday": "День рождения",
    }
    # "Show" reaches this filter already translated as the settings button.
    shown = {store.renpy.translation.translate_string(english, language="russian"): russian for english, russian in cells.items()}
    previous_replace_text = store.config.replace_text

    # "Interest - <line>" pops up when a like is found out. The line is the one her Info page shows, so it takes the
    # page's translation; two of the page's lines already say "love of" and need the bare noun here.
    INTEREST = "Interest - "
    interests = {"Beach": "Пляж", "Music": "Музыка"}

    def interest(text):
        line = text.strip()[len(INTEREST):]
        shown = interests.get(line) or store._lssb_card_text(line)
        return None if shown == line else text.replace(text.strip(), "Интерес — " + shown)

    def replace_text(text):
        if engine.game.preferences.language == "russian" and isinstance(text, str) and text.strip().startswith(INTEREST):
            found = interest(text)
            if found:
                return found
        if (engine.game.preferences.language == "russian" and isinstance(text, str) and len(text) < 24
                and store.renpy.get_screen("tv_guide")):
            found = cells.get(text.strip()) or shown.get(text.strip())
            if found:
                return text.replace(text.strip(), found)
        return text if previous_replace_text is None else previous_replace_text(text)

init 1192 python:
    config.replace_text = lssb_u2612_guide.replace_text

    # A ball gag turns every word of a line into one of these sounds: Russian letters for a Russian line.
    if type(getattr(store, "_MUFFLED_SOUNDS", None)) is tuple and len(_MUFFLED_SOUNDS) == 8:
        class _LssbMuffledSounds(tuple):
            russian = ("мм", "ммх", "ммф", "хмм", "ммпф", "ннх", "мммх", "мнн")
            def __getitem__(self, index):
                return self.russian[index] if renpy.game.preferences.language == "russian" else tuple.__getitem__(self, index)
        _MUFFLED_SOUNDS = _LssbMuffledSounds(_MUFFLED_SOUNDS)
