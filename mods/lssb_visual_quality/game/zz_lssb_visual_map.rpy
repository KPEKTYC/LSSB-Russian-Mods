# Pictures the game names but does not ship under that name.
init 998 python:
    # The game's scripts ask for these doors without the "house" attribute of its
    # layered image, which draws nothing. Point the names at the pictures it ships.
    for _lssb_door in ("bathroom", "bedroom2", "bedroom3"):
        if renpy.has_image("bg_door_house_" + _lssb_door, exact=True):
            renpy.image(("bg", "door", _lssb_door), "bg_door_house_" + _lssb_door)
