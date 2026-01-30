"""Simple GUI module with a Click Me button."""

import tkinter as tk


def on_click(label: tk.Label) -> None:
    label.config(text="Button clicked!")


def run_gui(message: str) -> None:
    root = tk.Tk()
    root.title("Hello GUI")
    root.geometry("320x160")

    label = tk.Label(root, text=message)
    label.pack(pady=10)

    button = tk.Button(root, text="Click Me", command=lambda: on_click(label))
    button.pack(pady=5)

    root.mainloop()


if __name__ == "__main__":
    run_gui("Hello, world!")
