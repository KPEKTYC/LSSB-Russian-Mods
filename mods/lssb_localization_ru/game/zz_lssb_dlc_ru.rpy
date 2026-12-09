# DLC lines whose variables carry English words: the value is shown in Russian, the variable stays as it is.
init 1185 python in lssb_dlc:
    import re
    import renpy as engine
    import store
    _constant = True
    seasons = {'spring': 'весны', 'summer': 'лета', 'fall': 'осени', 'autumn': 'осени', 'winter': 'зимы'}
    days = {'monday': 'в понедельник', 'tuesday': 'во вторник', 'wednesday': 'в среду', 'thursday': 'в четверг',
        'friday': 'в пятницу', 'saturday': 'в субботу', 'sunday': 'в воскресенье'}
    # Values the string table does not hold, or holds in another role.
    values = {
        'Leo': 'Лео', 'Noah': 'Ной', 'Sam': 'Сэм', 'Hope': 'Хоуп', 'Ivy': 'Айви', 'Rose': 'Роуз',
        'he': 'он', 'she': 'она', 'his': 'его', 'her': 'её',
    }

    def season(value):
        return seasons.get(str(value).lower(), value)

    def on_day(value):
        return days.get(str(value).lower(), value)

    def text(value):
        if engine.game.preferences.language != 'russian' or not isinstance(value, str):
            return value
        if value in values:
            return values[value]
        found = engine.translation.translate_string(value, 'russian')
        return store._lssb_person_name(value) if found == value else found

    def pick(value, **forms):
        # A word whose Russian form depends on the sentence: [lssb_dlc.pick(sm_him, him='ему', her='ей')].
        return forms.get(str(value).replace(' ', '_'), value)

    def case(value, form):
        # "с Майком", "у Майка", "на Эмму": a cast name after a preposition.
        # shortcut: names in "-а" and men's names ending in a hard consonant change; other names stay as they are.
        name = store._lssb_person_name(value)
        if name == value or name in womens_names:
            return name
        if name[-1:] == 'а':
            before = name[-2:-1].lower()
            return name[:-1] + {'gen': 'и' if before in 'гкхжчшщ' else 'ы', 'acc': 'у', 'dat': 'е',
                'ins': 'ей' if before in 'жчшщц' else 'ой', 'pre': 'е'}[form]
        if name[-1:].lower() not in 'бвгдзклмнпрстфх':
            return name
        return name + {'gen': 'а', 'acc': 'а', 'dat': 'у', 'ins': 'ом', 'pre': 'е'}[form]

    # Women's names that end in a hard consonant: they keep one form.
    womens_names = ('Алексис', 'Кэт', 'Клэр', 'Морган', 'Виолен')

    def names(value, last=' и ', form=None):
        # "Aletta, Audrey and Shiori", "Anna or Sasha": the game joins the live names with English words.
        parts = [case(part, form) if form else store._lssb_person_name(part) for part in re.split(r', | and | or ', str(value)) if part]
        return ', '.join(parts) if len(parts) < 2 or last == ', ' else ', '.join(parts[:-1]) + last + parts[-1]

    previous_replace_text = store.config.replace_text

    def replace_text(value):
        if previous_replace_text is not None:
            value = previous_replace_text(value)
        if engine.game.preferences.language != 'russian':
            return value
        # ac/sweettalk.rpy puts the name into the pickup line before the line is said.
        hit = re.fullmatch(r'([^\r\n]+) touches my shirt\.', value)
        if hit:
            return store._lssb_person_name(hit.group(1)) + ' трогает мою рубашку.'
        return value

init 1186 python:
    config.replace_text = lssb_dlc.replace_text
