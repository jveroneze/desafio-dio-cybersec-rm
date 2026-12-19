from pynput import keyboard


def on_press(key):
  try:
    print(f"Caractere: {key.char}")
  except AttributeError:
    print(f"Tecla especial: {key}")

  if key == keyboard.Key.esc:
    return False  # Encerra o listener


with keyboard.Listener(on_press=on_press) as listener:
  listener.join()
