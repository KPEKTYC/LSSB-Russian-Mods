# Shared by the visual and localization archives; identical compiled payload.
init 970 python in lssb_compat:
    import renpy as engine
    import store, types, inspect, hashlib, ast, textwrap
    from store import renpy as api, config
    _constant = True
    disabled = {}
    native_hashes = {}
    expected = {'main_menu_steam': '9a1b98d8a6a85749349dd1de5fc8dfa81698e70f8bb50debac55ceafe3b57cf7', 'game_menu': '876d9e6ad5ca1c01aad9bf4c725619424c647ec2515e4eaf43a3cb4700650bec', 'actions': '4db6b4a0a8791fc1e44094e0fb869215ca590ffaf035fd3a0dd8259f9fcc98d7', 'appearance': '00dd367504a9aeb10bb2b619bbc03ac707fb759f10eb48b620ab5835f0f31f15', 'cheats_attr_change': '6870c2497b1d08f7988fd4e28729428e98f2dc792614724eccb82c97596e9e48', 'choice': '2c6469af7410b416ba2f276073be646641044cb5ad2c46c259a953654f0ac6ef', 'choose_gift': '10afb22c99ab98ccc45abf46cf55e1b86772c30491e943f4dcc84560f0d72772', 'contact_name_line': 'a16b27076f1f7419ffad7bf909ee5866e001c2bf733a7d128e72c422bac7e4df', 'file_slots': '38bc08f2cfb1aae9b0b72ffe8547da88cc901c219e86b017f41b06ba5489b52f', 'get_birthday_screen': 'e1f264fc927036532b25041523d0511dafce3ea68702a89dfffc5af87670db9c', 'get_start_date_screen': '79424a77e4731582c7f0c97fcdf20093e5762c506b06a545c3ac1d523966bad0', 'help': '59930efaed3d2c46b250abdaaede03a05cd87fa62dd7ef5913d6a8c33ab7f3eb', 'housemap': 'd9e3533d08cb69dfb41987e9cbff295d824bd86d5d79b6f39911c43d95084f22', 'inventory': '8bb235f3e0e82859048497c929af78b8e2fb6b7badf12051a7c1c0886128dce5', 'mallmap': '3520b7bd3d0e16aea2d80156a6a8486fafd7be948d5cde71f63ed41ef10a712a', 'map': 'b0cc979a5ffe3fd73c402b239f0b638adea859e34d85ffa5c642a98bfa47befd', 'map_locations': 'ed2659c57f4f9737eb3544e06ccaae002279054b166a169a03ef657d462476d7', 'notification_popup': 'c2fecf54c32c738c5aba7ceae2f64ed962e5e181ff511fa18fbaed97cf560ae5', 'npc_info': '4c07c68e4c203e5eeb8df498362dea9f55e12198f10223071f1ffa35a7f65abc', 'old_ui_helper': '65beb96cd806acc6fe75be17277bd788006e46daf9720abb93891d7036a588af', 'overlay_ui': 'b78fbd60fa2244ccd4013d48ec5654578f0cd01fb634b11f062af660ee8db8fd', 'preferences': '994bccfabdd2e2c50d595849d6588c2ff3adf2fba511047351f8ca91eb72e711', 'shopping': '1ec272cdf159408a0e726ee982205ab14434ba19f33a9bf6b0c3fb3bcef0b283', 'smartphone': '03e79f468f848fbe7b4a6ebcc2c5407be9398fa2d97b0447dc24778ab1dd6d55', 'story_tracker': '5dfcb6fff312bc4f268308c8a891f75dbb6fcd1991b481cf9af7b5bbda61c712', 'tooltip': 'a1bfaf12c36e3f85c55144a0cb5c3f041a4ad2ae14c69e598dec6f4093f75d21', 'tooltip_old_ui': 'c9adfcbaa6b63d2cb556935d168e8b2a9f286d3b6819f531d87bcb75a533492b', 'nvl_phonetext': '12777b1c72b88368e7b6c4e95e6b9d5c4a14c8ac59001536469cf47c8503ac36', 'select': 'acb8ba40891b1e584d417406cf49e42caaf6295c2477e4ee1836e929dbe48cce'}
    # The previous game version (26.11.0d) stays supported. Copies in `also` fit its screen as well;
    # a copy in `only` belongs to that version alone and leaves quietly on any other.
    also = {'smartphone': 'd2b95131b5cdfb30a63abc2a6e168ea8f0562cb0b6a9582c659eb7a239624811', 'story_tracker': 'f296d6dc401deb9b52dc6e19c36e4fe452bafd6d22dd7119b7e257958aec9f5b'}
    only = {('map', 'lssb_visual_ui_26_8_0d'): 'a58b9b00aa8265401ca33a7da0c2a19ba1c05127a44f3322a53b7039c905142f'}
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
