# Story tracker texts and choice captions new in game 26.11.1.
init 1010 python:
    class LssbThreesomeNeeds(object):
        """The game's `threesome_needs` in Russian: " (Покорность 62 / 85)", or nothing once she is ready."""
        def __getitem__(self, girl):
            needs = store.threesome_needs[girl]
            return " (%s)" % ", ".join(_lssb_progress_text(part) for part in needs.split(", ")) if needs else ""

    lssb_threesome_needs = LssbThreesomeNeeds()
    _lssb_story_strings.update({
        "Wait for [bree.name] to call me on a weekday afternoon, and agree to meet her": "Дождаться, пока [bree.name] позвонит мне в будний день после обеда, и согласиться на встречу",
        "Work in my own office on a weekday afternoon and wait for [bree.name] to come to me, or ask her to come there when she calls": "Работать в своём кабинете в будний день после обеда и ждать, когда [bree.name] зайдёт ко мне, или позвать её туда, когда она позвонит",
        "Cassidy loves being walked outside on a leash.": "Кэссиди обожает гулять по улице на поводке.",
        "I refused to walk Cassidy outside on a leash, and sent her home when she tried to join Hanna's walk.": "Гулять с Кэссиди по улице на поводке я не стал, а когда она попыталась присоединиться к прогулке с Ханной, отправил её домой.",
        "Practice with the band at the studio on a booked night (book one from the phone, Settings, Manage the band)": "Порепетировать с группой в студии в забронированный вечер (бронь — в телефоне: «Услуги», «Управление группой»)",
        "Practice more with the band (the studio only opens on booked nights, from the phone, Settings, Manage the band)": "Ещё порепетировать с группой (студия открыта только в забронированные вечера; бронь — в телефоне: «Услуги», «Управление группой»)",
        "Samantha must accept that I see other girls": "Саманта должна смириться с тем, что я встречаюсь с другими девушками",
        "Get Emma and Samantha to love me enough before the mall date": "Добиться, чтобы Эмма и Саманта достаточно полюбили меня до свидания в торговом центре",
        "Make Emma and Samantha curious about girls and in the mood before the mall date": "Пробудить в Эмме и Саманте интерес к девушкам и возбудить обеих до свидания в торговом центре",
        "Emma must be ready for a threesome ([threesome_needs[emma]])": "Эмма должна быть готова к сексу втроём[lssb_threesome_needs[emma]]",
        "Samantha must be ready for a threesome ([threesome_needs[samantha]])": "Саманта должна быть готова к сексу втроём[lssb_threesome_needs[samantha]]",
        "Make Anna horny enough to share me with Kleio": "Возбудить Анну настолько, чтобы она согласилась делить меня с Клео",
        "Make Kleio horny enough to share me with Anna": "Возбудить Клео настолько, чтобы она согласилась делить меня с Анной",
        "I slept with one of them before the three of us could talk.": "Я переспал с одной из них раньше, чем мы успели поговорить втроём.",
        "Lavish must be ready for a threesome before she joins ([threesome_needs[lavish]])": "Лавиш должна быть готова к сексу втроём, прежде чем присоединится[lssb_threesome_needs[lavish]]",
        "The office harem came together without Audrey's initiative.": "Офисный гарем сложился без участия Одри.",
        "Meet Ayesha at the gym on Monday, Wednesday or Friday after Hanna introduces herself at the front desk": "Познакомиться с Айшей в спортзале в понедельник, среду или пятницу после того, как Ханна представится у стойки",
        "Take Palla out on an afternoon date for her birthday": "Пригласить Паллу на дневное свидание в её день рождения",
        "If I want to keep seeing other girls, make Samantha submissive enough before she talks about our relationship": "Если я хочу и дальше встречаться с другими девушками, сделать Саманту достаточно покорной до того, как она заговорит о наших отношениях",
        "[bree.name] works at my office instead of gaming all day, so she and Kat never became gaming rivals.": "[bree.name] работает у меня в офисе, а не играет целыми днями, поэтому соперницами по играм они с Кэт так и не стали.",
        "Wait 3 days, then stay in the living room on a weekend afternoon in spring or summer. They had better both be ready to share me, and each other.": "Подождать 3 дня, затем остаться в гостиной в выходной днём весной или летом. Лучше, чтобы обе были готовы делить и меня, и друг друга.",
    })

init 1173 python:
    # The labels are made at 1172 (zz_lssb_update2610i_ru.rpy).
    _lssb_progress_labels["Exhibitionism"] = "Эксгибиционизм"

init 1120 python:
    for _lssb_u26111_file, _lssb_u26111_captions in {
        "ch/bree/events/events_maid.rpy": {
            "Ask her to come to the office": "Позвать её в кабинет",
        },
        "ch/bree/fuck.rpy": {
            "Let her take charge": "Дать ей взять всё в свои руки",
        },
        "dlc_fafwm/ch/gen/archibald_death.rpy": {
            "Say you will be there": "Пообещать прийти",
        },
    }.items():
        lssb_textcompletion.menu_strings.setdefault(_lssb_u26111_file, {}).update(_lssb_u26111_captions)
