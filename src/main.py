import flet as ft
from pynput import keyboard
import time, pyttsx3, threading

tts_engine = pyttsx3.init()
tts_engine.connect('finished-utterance', lambda n, c: tts_engine.endLoop())

# tts_engine.say('this is just a test by master adi uwu')
# tts_engine.runAndWait()

# A reference to the Flet page, so we can access it from the hotkey thread
page_ref = ft.Ref[ft.Page]()
bubble_entry_ref = ft.Ref[ft.TextField]()

def hide_window() :
    page_ref.current.window.visible = False
    page_ref.current.update()
    return

def on_hotkey_activate() :
    visibility = page_ref.current.window.visible
    if visibility :
        page_ref.current.window.visible = False
        page_ref.current.update()
    else :
        page_ref.current.window.visible = True
        page_ref.current.update()
    return
    
def start_hotkey_listener() :
    hotkey = keyboard.GlobalHotKeys({
        '<ctrl>+<alt>': on_hotkey_activate
    })
    
    hotkey.start()
    hotkey.join()
    return

def say_shii(text) :
    if tts_engine._inLoop :
        tts_engine.endLoop()
    tts_engine.say(text)
    tts_engine.runAndWait()
    return

def speak() :
    global tts_engine
    
    if bubble_entry_ref.current.value.replace(' ', '').replace('\n', '').strip() == '' :
        return
    
    say_shii(bubble_entry_ref.current.value)
    return

def clear_bubble_entry() :
    bubble_entry_ref.current.value = ''
    bubble_entry_ref.current.update()
    return

def main(page: ft.Page) :
    page_ref.current = page
    
    page.window.width = 500
    page.window.height = 240
    page.window.opacity = 0.8
    # page.window.center()
    page.window.alignment = ft.Alignment(1, 0.85)
    page.update()
    
    page.window.always_on_top = True
    page.window.visible = False
    page.window.title_bar_hidden = True
    page.window.title_bar_buttons_hidden = True
    page.update()
    
    page.title = 'Convenient Text Bubble'
    
    title_bar = ft.Row(
        [
            ft.WindowDragArea(
                ft.Container(
                    padding = 10
                ),
                expand = True,
            ),
            ft.IconButton(
                ft.Icons.VISIBILITY_OFF,
                icon_color = '#16E9DB',
                tooltip = 'hide',
                on_click = lambda _: hide_window()
            ),
            ft.IconButton(
                ft.Icons.REMOVE_CIRCLE,
                icon_color = '#ff0000',
                tooltip = 'close',
                on_click = lambda _: page.window.close()
            ),
        ]
    )
    
    convenient_bubble_entry = ft.TextField(
        ref = bubble_entry_ref,
        hint_text = 'type away your secrets, baby boy~',
        label = 'convenient bubble',
        min_lines = 5,
        max_lines = 5,
        password = False,
        can_reveal_password = True,
        multiline = True,
        text_style = ft.TextStyle(font_family = 'Consolas'),
        fill_color = '#ffffff',
        counter_text = '{value_length}'
    )
    
    toolkit = ft.Container(
        ft.GridView(
            runs_count = 3,
            expand = True
        ),
        width = 150,
        height = 140,
        alignment = ft.alignment.center,
        padding = 10,
        border_radius = 10,
        border = ft.border.all(1, '#000000')
    )
    
    toolkit.content.controls = [
        ft.IconButton(
            ft.Icons.RECORD_VOICE_OVER,
            icon_color = '#000000',
            tooltip = 'voice over',
            on_click = lambda _: speak(),
            icon_size = 16
        ),
        ft.IconButton(
            ft.Icons.DELETE,
            icon_color = '#000000',
            tooltip = 'clear',
            on_click = lambda _: clear_bubble_entry(),
            icon_size = 16
        ),
    ]
    
    convenient_bubble = ft.Row(
        [
            convenient_bubble_entry, 
            toolkit
        ],
        vertical_alignment = ft.CrossAxisAlignment.START
    )
    
    page.add(
        ft.Column([
            title_bar,
            convenient_bubble
        ])
    )
    
    page.run_thread(start_hotkey_listener)
    
    time.sleep(5)
    page.window.to_front()
    return

if __name__ == '__main__' :
    ft.app(target = main)