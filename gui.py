import FreeSimpleGUI as sg

import taskhub

DARK = "#1e1e2e"
BLUE = "#89b4fa"

sg.theme_add_new(
    "TaskHub",
    {
        "BACKGROUND": DARK,
        "TEXT": "#cdd6f4",
        "INPUT": "#313244",
        "TEXT_INPUT": "#cdd6f4",
        "SCROLL": "#45475a",
        "BUTTON": (DARK, BLUE),
        "PROGRESS": (BLUE, DARK),
        "BORDER": 0,
        "SLIDER_DEPTH": 0,
        "PROGRESS_DEPTH": 0,
    },
)
sg.theme("TaskHub")
sg.set_options(font=("Arial", 13), element_padding=(6, 6))


def selected_number(window):
    indexes = window["tasks"].get_indexes()
    if not indexes:
        raise ValueError("Спочатку виберіть завдання у списку")
    return indexes[0] + 1


def refresh(window, tasks):
    window["tasks"].update(values=tasks)
    window["text"].update("")


def main():
    tasks = taskhub.load_tasks()

    layout = [
        [sg.Text("TaskHub", font=("Arial", 20, "bold"))],
        [sg.Input(key="text", expand_x=True), sg.Button("Додати", size=10, bind_return_key=True)],
        [
            sg.Listbox(
                tasks,
                key="tasks",
                size=(40, 10),
                expand_x=True,
                enable_events=True,
                no_scrollbar=True,
                highlight_background_color=BLUE,
                highlight_text_color=DARK,
            )
        ],
        [
            sg.Button("Змінити", size=10, button_color=(DARK, "#f9e2af")),
            sg.Button("Виконати", size=10, button_color=(DARK, "#a6e3a1")),
            sg.Push(),
            sg.Button("Очистити все", size=12, button_color=(DARK, "#f38ba8")),
        ],
    ]
    window = sg.Window("TaskHub", layout, margins=(16, 16), finalize=True)
    for key in ("text", "tasks"):
        window[key].widget.configure(borderwidth=8, relief="flat", highlightthickness=0)

    while True:
        event, values = window.read()
        if event == sg.WIN_CLOSED:
            break

        try:
            if event == "tasks":
                window["text"].update(tasks[selected_number(window) - 1])
            elif event == "Додати":
                taskhub.add_task(tasks, values["text"])
                refresh(window, tasks)
            elif event == "Змінити":
                taskhub.edit_task(tasks, selected_number(window), values["text"])
                refresh(window, tasks)
            elif event == "Виконати":
                done = taskhub.complete_task(tasks, selected_number(window))
                refresh(window, tasks)
                sg.popup(f"Виконано: {done}")
            elif event == "Очистити все":
                if sg.popup_yes_no("Видалити всі завдання?") == "Yes":
                    taskhub.clear_tasks(tasks)
                    refresh(window, tasks)
        except ValueError as error:
            sg.popup_error(error)

    window.close()


if __name__ == "__main__":
    main()
