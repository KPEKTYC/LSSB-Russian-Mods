# HD copies ("name@2.webp") of the game's pictures: one switch, and a check that a copy is up to date.
# The engine shows a copy whenever the file exists, so after a game update an old copy would hide the
# redrawn picture. hd_originals.json keeps the size of the picture each copy was made from
# (tools/hd_originals.py); if the game's file is different now, the game's own picture is shown.
default persistent.lssb_hd_pictures = True

init 979 python in lssb_hd:
    import renpy as engine
    import store, json, os
    from store import renpy as api
    _constant = True
    originals = {}
    outdated = frozenset()
    # Game picture -> our own version of it, for pictures that are redrawn instead of copied.
    replaced = {}
    installed = False
    original_choose = None

    def enabled():
        return store.persistent.lssb_hd_pictures is not False

    def game_size(name):
        # A loose file goes before the archives, as in the engine's loader.
        try:
            return os.path.getsize(engine.loader.transfn(name))
        except Exception:
            pass
        for path, index in engine.loader.archives:
            if name in index and not path.replace("\\", "/").rpartition("/")[2].startswith("zzzzzz_lssb_"):
                return sum(part[1] + len(part[2] or b"" if len(part) > 2 else b"") for part in index[name])
        return None

    def find_outdated():
        found = set()
        for name, size in originals.items():
            now = game_size(name)
            if now is not None and now != size:
                found.add(name)
        return frozenset(found)

    def choose(self):
        name = self.filename
        if self.oversample is None and name in originals:
            # Icons and the phone belong to the mod's interface: only the check applies to them.
            if name in outdated or (not enabled() and not name.startswith("gui/")):
                return self
            if name in replaced:
                return replaced[name]
        return original_choose(self)

    def replace_image(name, picture, fits=False):
        """Show `picture` instead of the image `name`, under the same switch and check if possible.
        `fits`: the caller already knows that the picture suits this game version."""
        global outdated
        native = engine.display.image.images.get((name,))
        filename = getattr(native, "filename", None)
        if installed and type(native) is engine.display.im.Image and native.oversample is None and filename in originals:
            replaced[filename] = picture
            if fits:
                outdated = outdated - {filename}
        else:
            api.image(name, picture)

    def set_enabled(value):
        store.persistent.lssb_hd_pictures = bool(value)
        api.free_memory()
        api.restart_interaction()

    if store.lssb_compat.require('HD-картинки', ('renpy.display.im.Image.get_oversampled_image', 'renpy.loader.archives', 'renpy.display.image.images')):
        try:
            with api.open_file("lssb_visual_quality/hd_originals.json", encoding="utf-8") as source:
                originals = json.load(source)
            outdated = find_outdated()
            # Classes keep our wrapper when Ren'Py reloads itself: never wrap it again.
            original_choose = engine.display.im.Image.get_oversampled_image
            original_choose = getattr(original_choose, "lssb_native", original_choose)
            choose.lssb_native = original_choose
            engine.display.im.Image.get_oversampled_image = choose
            installed = True
            if outdated:
                api.log("LSSB HD: the game has other versions of %d pictures, its own are shown: %s" % (len(outdated), ", ".join(sorted(outdated)[:20])))
        except Exception as error:
            originals, outdated = {}, frozenset()
            api.log("LSSB HD: no check of the copies: " + type(error).__name__)
