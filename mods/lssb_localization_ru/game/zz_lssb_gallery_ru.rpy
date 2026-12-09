# Main menu and pause menu: a lock beside GALLERY opens it before the first ending; the main menu loses
# the column of the publisher's other games. Russian-only copies of main_menu_steam and game_menu:
# zz_lssb_compat.rpy drops them when the game changes those screens, and the native menus come back.

init 1190 python:
    # screens.rpy adds the cross-promotion column to the main menu only while this screen exists.
    renpy.display.screen.screens.pop(("advertising", None), None)
    renpy.display.screen.screens_by_name.get("advertising", {}).pop(None, None)

define lssb_gallery_locked_tip = "Галерея открывается после первой концовки.\nЗамок открывает её сейчас, но в ней видны сцены, до которых вы ещё не дошли. Это может испортить впечатление от игры. На свой страх и риск."
define lssb_gallery_open_tip = "Галерея открыта досрочно.\nНажмите на замок, чтобы снова закрыть её до первой концовки."

# The game's own lock icon on a short button: the two ends of the menu button image (its pill spans x 35..389 of 426).
image lssb_gallery_lock_idle = Composite((48, 39), (0, 0), Crop((35, 0, 24, 39), "gui/box_w_transparent.png"), (24, 0), Crop((366, 0, 24, 39), "gui/box_w_transparent.png"))
image lssb_gallery_lock_hover = Transform("lssb_gallery_lock_idle", matrixcolor=BrightnessMatrix(0.25))

style lssb_gallery_lock_button:
    xysize (48, 39)
    background "lssb_gallery_lock_idle"
    hover_background "lssb_gallery_lock_hover"

# The game enables GALLERY once an ending sets persistent.start_plus. The lock keeps its own flag,
# so it does not also unlock New Game+, and it can be closed again.
screen lssb_gallery_button(prefix):
    style_prefix prefix
    fixed:
        fit_first True
        xalign 0.5
        textbutton "GALLERY" action [SensitiveIf(persistent.start_plus or persistent.lssb_gallery_open), If(GALLERY_WARNING, ShowMenu("main_gallery"), ShowMenu("warning_gallery"))]
        if not persistent.start_plus:
            button:
                style "lssb_gallery_lock_button"
                xpos 1.0
                xoffset 8
                yalign 0.5
                action ToggleField(persistent, "lssb_gallery_open", true_value=True, false_value=None)
                tooltip (lssb_gallery_open_tip if persistent.lssb_gallery_open else lssb_gallery_locked_tip)
                add "gui/icons/icon_lock.png" align (0.5, 0.5) alpha (0.35 if persistent.lssb_gallery_open else 1.0)

screen lssb_gallery_tip():
    $ lssb_gallery_tooltip = GetTooltip()
    if isinstance(lssb_gallery_tooltip, str) and lssb_gallery_tooltip.startswith("Галерея"):
        nearrect:
            focus "tooltip"
            preferred_side "top"
            has frame
            style "tooltips_frame"
            xmaximum 380
            text lssb_gallery_tooltip style "tooltips_text" xalign 0.0

screen main_menu_steam():
    variant "lssb_ui_ru_26_8_0d"
    tag menu
    add "gui/main/mainmenu_bg.png"
    window:
        style_prefix "main_menu"
        xalign 0.5
        yalign 0.97
        if not is_sub_screen():
            vbox:
                if persistent.start_plus:
                    textbutton "+START+" action Start("start_plus") default_focus (2 if check_controller() else 0)
                textbutton "START" action Start() default_focus check_controller()
                textbutton "LOAD" action ShowMenu("load")
                null height 20
                textbutton "OPTIONS" action ShowMenu("preferences")
                use lssb_gallery_button("main_menu")
                textbutton "CONTROLS" action ShowMenu("help")
                textbutton "ABOUT" action ShowMenu("credits")
                null height 20
                textbutton "QUIT" action Quit()

    if gui.show_name:
        $ te = "[config.version]" + ("-demo" if demo else "-weekly" if weekly else "")
        hbox:
            align (1.0, 0.98)
            spacing 5
            text te:
                align (0.5, 0.5)
                size 18
                font "exo2_light"
                color "#ffffff"
                alt f'Love and Sex: Second Base main menu. version: {te}.'
            textbutton "📄" action ShowMenu("changelog") align (0.5, 0.5) style "bug_button"
    use lssb_gallery_tip

screen game_menu(title='', scroll=None, yinitial=0.0, spacing=0):
    variant "lssb_ui_ru_26_8_0d"
    tag menu
    style_prefix "game_menu"
    key ["K_ESCAPE", "mouseup_3", "pad_b_press"] action Return()
    modal True
    if not is_sub_screen():
        vbox:
            spacing 5
            align 0.5, 0.5
            frame:
                background Frame("gui/prompt/prompt_box.png")
                xsize 760
                align 0.5, 0.5
                has vbox
                spacing 5
                align 0.5, 0.5
                null height 10
                textbutton "RESUME" action Return() default_focus check_controller()
                textbutton "SAVE" action [ShowMenu("game_save"), Hide("game_menu")]
                textbutton "LOAD" action ShowMenu("load")
                textbutton "OPTIONS" action ShowMenu("preferences")
                use lssb_gallery_button("game_menu")
                if renpy.variant("pc"):
                    textbutton _("CONTROLS") action ShowMenu("help")
                null height 10
                textbutton "MAIN MENU" action MainMenu(confirm=True)
                textbutton "QUIT" action Quit(confirm=True)
                null height 15
            hbox:
                xsize 760
                xalign 0.5
                textbutton "Report Bug" action OpenURL("https://discord.com/channels/392691429840781315/481382104802918400") style "bug_button" xalign 0.0
                textbutton "📄" action ShowMenu("changelog") style "bug_button" xalign 1.0
        use lssb_gallery_tip
