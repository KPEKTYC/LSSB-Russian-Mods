# When Ren'Py reloads itself in the same process (the Reload button of the error screen), the engine's
# modules and classes keep the mod's wrappers, while everything the wrappers use is gone until the mod
# loads again. So the native functions go back first; the modules wrap them anew in their own turn.
python early hide:
    import renpy as engine
    for _path in ("display.im.Image.get_oversampled_image", "gl2.live2d.Live2D.render", "gl2.live2d.update_states",
            "display.render.redraw", "display.swdraw.SWDraw.load_texture", "character.ADVCharacter.prefix_suffix",
            "substitutions.interpolate"):
        _owner = engine
        *_parents, _name = _path.split(".")
        for _parent in _parents:
            _owner = getattr(_owner, _parent, None)
        _native = getattr(getattr(_owner, _name, None), "lssb_native", None)
        if _native is not None:
            setattr(_owner, _name, _native)
