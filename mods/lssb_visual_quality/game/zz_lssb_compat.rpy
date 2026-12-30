# Shared by the visual and localization archives; identical compiled payload.
init 970 python in lssb_compat:
    import renpy as engine
    import store, types, inspect, hashlib, ast, textwrap
    from store import renpy as api, config
    _constant = True
    disabled = {}
    native_hashes = {}
    expected = {'main_menu_steam': '9a1b98d8a6a85749349dd1de5fc8dfa81698e70f8bb50debac55ceafe3b57cf7', 'game_menu': '876d9e6ad5ca1c01aad9bf4c725619424c647ec2515e4eaf43a3cb4700650bec', 'actions': '5e5a15148cbfb3b23f29f8932df32a0d8fc68c118143a4ef973c4fb50e565569', 'appearance': '41483d43d27a29d9d0d7b26587eb66d315111c49510242cec50bc35d6fff365e', 'cheats_attr_change': '29c4a48f15e02bfcf6f1f9201fb87141d21b850fc49f984ce503ba3f8ae2b513', 'choice': '2c6469af7410b416ba2f276073be646641044cb5ad2c46c259a953654f0ac6ef', 'choose_gift': 'f0ff2387097e0b1b1c5a244e8d4a289a2564fb866408d960c6acde19599011eb', 'contact_name_line': 'a16b27076f1f7419ffad7bf909ee5866e001c2bf733a7d128e72c422bac7e4df', 'file_slots': '38bc08f2cfb1aae9b0b72ffe8547da88cc901c219e86b017f41b06ba5489b52f', 'get_birthday_screen': '7fea796569c975d3e99c23566c08bba6212fa7782e8bc440e6d1ca9a4fa6c065', 'get_start_date_screen': '130f64e7eeb50a9abec54c9c2de532f3e1f0b1799766605043d5ecb9a23dc474', 'help': '59930efaed3d2c46b250abdaaede03a05cd87fa62dd7ef5913d6a8c33ab7f3eb', 'housemap': 'd9e3533d08cb69dfb41987e9cbff295d824bd86d5d79b6f39911c43d95084f22', 'inventory': '40a21bf96e53174a5bc9f1209e09bb8e018e6ea7113ec5072288e39c576e2a9a', 'mallmap': '3520b7bd3d0e16aea2d80156a6a8486fafd7be948d5cde71f63ed41ef10a712a', 'map_locations': 'ed2659c57f4f9737eb3544e06ccaae002279054b166a169a03ef657d462476d7', 'notification_popup': 'c2fecf54c32c738c5aba7ceae2f64ed962e5e181ff511fa18fbaed97cf560ae5', 'npc_info': 'a8c4a63ebe0e7ffd351da14e048049024faea3fb25037fb8b381076cc51ded0c', 'old_ui_helper': '65beb96cd806acc6fe75be17277bd788006e46daf9720abb93891d7036a588af', 'overlay_ui': 'f9f207778f3a72fdca191bfc8b69780006b3558419836c920f744b396645cc2f', 'preferences': 'e87b837dd17fdc50e4f1e99f7372a4115a7df9794a5fec726499b826e973c7f0', 'shopping': '1ec272cdf159408a0e726ee982205ab14434ba19f33a9bf6b0c3fb3bcef0b283', 'smartphone': '24e7b6e1276beb965ec39b0a7e98f29a39736f39e03e7f6a4db41f44724e275d', 'story_tracker': '125dfaf58490ea5ce9f78f03dada3ffff87129a17e61d47103d41390b274d267', 'tooltip': 'a1bfaf12c36e3f85c55144a0cb5c3f041a4ad2ae14c69e598dec6f4093f75d21', 'tooltip_old_ui': 'c9adfcbaa6b63d2cb556935d168e8b2a9f286d3b6819f531d87bcb75a533492b', 'nvl_phonetext': '12777b1c72b88368e7b6c4e95e6b9d5c4a14c8ac59001536469cf47c8503ac36', 'select': 'acb8ba40891b1e584d417406cf49e42caaf6295c2477e4ee1836e929dbe48cce'}
    # Copies in `also` fit the screen of another game version as well (screen: hash); a copy in `only`
    # ((screen, variant): hash) belongs to that version alone and leaves quietly on any other.
    also = {}
    only = {}
    _module = types.ModuleType('lssb_screen_contracts')
    exec(compile('"""Version-independent structural contracts for Ren\'Py screen trees.\n\nCapture before screen preparation. Ignore source coordinates and compilation\ncaches, never actions, conditions, defaults, parameters or screen-use arguments.\nUnknown types fail closed. No game expressions are evaluated by this module.\n"""\nimport hashlib\nimport json\nimport types\n\nIGNORED = frozenset((\'location\', \'serial\', \'analysis\', \'prepared\', \'ast\',\n                     \'bytecode\', \'hash\', \'docstring\', \'linenumber\', \'filename\'))\n\ndef normalize(value):\n    if value is None or isinstance(value, (str, int, float, bool)):\n        return value\n    if isinstance(value, (tuple, list)):\n        return [normalize(x) for x in value]\n    if isinstance(value, dict):\n        return {str(k): normalize(v) for k,v in sorted(value.items(), key=lambda p:str(p[0]))}\n    if isinstance(value, (set, frozenset)):\n        return sorted([normalize(x) for x in value], key=repr)\n    if isinstance(value, (types.FunctionType, types.BuiltinFunctionType, type)):\n        return [\'callable\', value.__module__, value.__qualname__]\n    cls = type(value)\n    if cls.__name__ == \'PyCode\':\n        return [\'PyCode\', value.source, value.mode]\n    if cls.__module__.startswith((\'renpy.sl2.\', \'renpy.parameter\', \'renpy.ast\', \'renpy.atl\')):\n        fields = vars(value) if hasattr(value, \'__dict__\') else {k:getattr(value,k) for k in cls.__slots__}\n        return [cls.__module__, cls.__name__, {k: normalize(v) for k,v in sorted(fields.items()) if k not in IGNORED}]\n    raise TypeError(\'Unsupported contract node: \'+cls.__module__+\'.\'+cls.__name__)\n\ndef fingerprint(value):\n    return hashlib.sha256(json.dumps(normalize(value),ensure_ascii=True,sort_keys=True).encode()).hexdigest()\n', 'lssb_screen_contracts', 'exec'), _module.__dict__)

    def resolve(path):
        value = store if path.startswith('store.') else engine
        for part in path.split('.')[1:]:
            value = getattr(value, part, None)
            if value is None:
                break
        return value

    def require(name, paths=(), lists=(), dimensions=False):
        missing = [p for p in paths if resolve(p) is None]
        missing.extend(p for p in lists if not hasattr(resolve(p), 'append'))
        if dimensions and (config.screen_width, config.screen_height) != (1280,720):
            missing.append('virtual resolution')
        if missing:
            disabled[name] = ', '.join(missing)
            return False
        return True

    def method_matches(value, expected_hash):
        try:
            source = ast.dump(ast.parse(textwrap.dedent(inspect.getsource(value))), include_attributes=False)
            return hashlib.sha256(source.encode()).hexdigest() == expected_hash
        except Exception:
            return False

    def messages():
        names = {'map':'Карта города','map_locations':'Карта города','housemap':'Карта дома','mallmap':'Карта ТЦ',
            'smartphone':'Телефон','story_tracker':'Сюжетное меню','appearance':'Внешность',
            'inventory':'Инвентарь','choose_gift':'Подарки','npc_info':'Карточка персонажа',
            'preferences':'Настройки','tooltip':'Подсказки','tooltip_old_ui':'Подсказки старого интерфейса',
            'actions':'Активности','overlay_ui':'Панель интерфейса','choice':'Варианты ответа','nvl_phonetext':'Переписка','select':'Выбор в магазине','main_menu_steam':'Главное меню','game_menu':'Меню паузы'}
        return [names.get(name, name) + ': используется штатный вариант (' + reason + ').' for name,reason in sorted(disabled.items())]

    # A hash covers screen structure, predicates, actions and parameters; it
    # excludes line numbers, file paths and compiler caches. It is NOT a game
    # version hash. A changed screen falls back independently of other screens.
    for name in expected:
        native = engine.display.screen.screens.get((name, None))
        try:
            native_hashes[name] = _module.fingerprint(native.function) if native else None
        except Exception:
            native_hashes[name] = None
    for key in list(engine.display.screen.screens):
        name, variant = key
        if isinstance(variant, str) and variant.startswith('lssb_') and name in expected:
            fits = native_hashes[name] == only[key] if key in only else native_hashes[name] in (expected[name], also.get(name, expected[name]))
            if not fits or (config.screen_width,config.screen_height)!=(1280,720):
                del engine.display.screen.screens[key]
                # A screen this game version does not have needs no copy: nothing to report.
                if key not in only and (name, None) in engine.display.screen.screens:
                    disabled[name] = 'экран игры изменён'

    for name, reason in disabled.items():
        api.log('LSSB compatibility: native fallback for '+name+': '+reason)
