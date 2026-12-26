# City assets only; retain the game's virtual resolution and seasonal picker.
# The pictures redraw the 26.11.0d city. Game 26.11.1 has a new, bigger one with other places on it,
# so they are used only together with our copy of the old map screen (see `only` in zz_lssb_compat.rpy).
init 998 python:
    _lssb_visual_map_logical_size = (1280, 720)
    _lssb_visual_map_assets = {('spring', 'day'): 'lssb_visual_quality/maps/map_season_day_spring.webp', ('spring', 'night'): 'lssb_visual_quality/maps/map_season_night_spring.webp', ('summer', 'day'): 'lssb_visual_quality/maps/map_season_day_summer.webp', ('summer', 'night'): 'lssb_visual_quality/maps/map_season_night_summer.webp', ('fall', 'day'): 'lssb_visual_quality/maps/map_season_day_fall.webp', ('fall', 'night'): 'lssb_visual_quality/maps/map_season_night_fall.webp', ('winter', 'day'): 'lssb_visual_quality/maps/map_season_day_winter.webp', ('winter', 'night'): 'lssb_visual_quality/maps/map_season_night_winter.webp'}
    if (config.screen_width, config.screen_height) == (1280,720) and ("map", "lssb_visual_ui_26_8_0d") in renpy.display.screen.screens:
        for (_lssb_season, _lssb_light), _lssb_map_path in _lssb_visual_map_assets.items():
            if not renpy.has_image("bg_map_season_%s_%s" % (_lssb_light, _lssb_season), exact=True):
                continue
            lssb_hd.replace_image("bg_map_season_%s_%s" % (_lssb_light, _lssb_season),
                Image(_lssb_map_path, oversample=4, mipmap=True), fits=True)

    # The game's scripts ask for these doors without the "house" attribute of its
    # layered image, which draws nothing. Point the names at the pictures it ships.
    for _lssb_door in ("bathroom", "bedroom2", "bedroom3"):
        if renpy.has_image("bg_door_house_" + _lssb_door, exact=True):
            renpy.image(("bg", "door", _lssb_door), "bg_door_house_" + _lssb_door)
