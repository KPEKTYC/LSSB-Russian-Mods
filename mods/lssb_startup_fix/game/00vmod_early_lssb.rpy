# The game 26.11 has its own accelerator for loading scripts (00vmod_early), but it only starts
# when a loose folder game/vmod exists, and the released game keeps that code inside an archive.
# This file loads right after it and starts it by the game's own functions.
# Copyright (c) 2026 KPEKTYC. LSSB Noncommercial Attribution License 1.0.
python early in lssb_startup_early:
    import os
    import renpy
    import store

    started = False
    game = getattr(store, "_vmod_early", None)
    native_update = renpy.script.Script.update_bytecode

    def only_folder_missing():
        """The game's own conditions, without the folder one."""
        return (renpy.version_tuple[0] == 8 and os.environ.get("VMOD_FASTBOOT") != "0"
            and not game.stats["on"] and not os.path.isdir(os.path.join(renpy.config.gamedir, "vmod"))
            and not os.path.exists(game._path("vmod_early.off")))

    def restore():
        """The game undoes this itself during init; the second look keeps a changed game safe."""
        if game is None or not started:
            return
        if renpy.script.Script.update_bytecode is getattr(game, "_update_bytecode", None):
            renpy.script.Script.update_bytecode = native_update
        while game._patched:
            owner, name, value = game._patched.pop()
            setattr(owner, name, value)

    try:
        if (game is not None and only_folder_missing() and game._code_ok() and game._state["real"] is None
            and callable(game._update_bytecode) and callable(game._rollback_off) and not game._patched):
            game._read()
            started = True
            game._rollback_off()
            game._state["real"] = native_update
            renpy.script.Script.update_bytecode = game._update_bytecode
            game.stats["on"] = True
    except Exception:
        restore()
        started = False

init 1000 python in lssb_startup_early:
    restore()
