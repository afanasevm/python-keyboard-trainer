import tkinter as tk
from tkinter import ttk
from config import (project_name, window_size, min_height, min_width, icon,
                    menu_bg, menu_buttons_bg, menu_text_color,
                    game_bg, game_buttons_bg, game_text_color,
                    directory)
from functions import read_files_in_directory, get_stats
from screen_controller import ScreenController

class ScreenView(tk.Tk):
    def __init__(self):
        super().__init__()
        self.controller = ScreenController(self)

        self.iconphoto(True, tk.PhotoImage(file=icon))
        self.title(project_name)
        self.geometry(window_size)
        self.minsize(min_width, min_height)

        self.menu = tk.Frame(self)
        self.choise_level = tk.Frame(self)
        self.game = tk.Frame(self)
        self.add_levels = tk.Frame(self)
        self.statistics = tk.Frame(self)

        self.setup_menu_frame()

    def setup_menu_frame(self):
        self.clear_frame(self.menu)
        self.menu.config(bg=menu_bg)

        style = ttk.Style()
        style.configure('menu_buttons.TButton', font=('Courier New', 50), foreground=menu_text_color,
                        background=menu_buttons_bg)

        play_button = ttk.Button(self.menu, text='Тренировка печати', style='menu_buttons.TButton',
                                 command=self.controller.open_choise_level)
        play_button.pack(fill='both', pady=20)

        add_level_button = ttk.Button(self.menu, text='Добавить уровень', style='menu_buttons.TButton',
                                      command=self.controller.open_add_levels)
        add_level_button.pack(fill='both', pady=20)

        statistics_button = ttk.Button(self.menu, text='Статистика', style='menu_buttons.TButton',
                                       command=self.controller.open_statistics)
        statistics_button.pack(fill='both', pady=20)

        save_button = ttk.Button(self.menu, text='Сохраниться', style='menu_buttons.TButton', command=self.controller.save)
        save_button.pack(fill='both', pady=20)

        reset_button = ttk.Button(self.menu, text='Сбросить статистику', style='menu_buttons.TButton',
                                  command=self.controller.reset)
        reset_button.pack(fill='both', pady=20)

        exit_button = ttk.Button(self.menu, text='Выйти', style='menu_buttons.TButton', command=self.controller.exit)
        exit_button.pack(fill='both', pady=20)

        self.menu.pack(fill='both', expand=True)

    def setup_choise_level(self):
        self.clear_frame(self.choise_level)
        self.choise_level.config(bg=menu_bg)

        label_style = ttk.Style()
        label_style.configure('choise_labels.TLabel', font=('Courier New', 60), foreground=menu_text_color,
                        background=menu_buttons_bg, anchor="center")
        choise = ttk.Label(self.choise_level, text='Выберите уровень:', style='choise_labels.TLabel')
        choise.pack(fill='both', pady = 50)

        combobox_style = ttk.Style()
        combobox_style.configure('choise_labels.TCombobox', font=('Courier New', 30), foreground=menu_text_color,
                              background=menu_buttons_bg, anchor="center")
        self.list = ttk.Combobox(self.choise_level, values=read_files_in_directory(directory), style='choise_labels.TCombobox')
        self.list.set("Выберите вариант")
        self.list.pack(fill='both', pady = 50)

        style = ttk.Style()
        style.configure('menu_buttons.TButton', font=('Courier New', 60), foreground=menu_text_color,
                        background=menu_buttons_bg)
        start_button = ttk.Button(self.choise_level, text='Начать тренировку', style='menu_buttons.TButton', command=self.controller.open_game)
        start_button.pack(fill='both', pady=50)

        back_button = ttk.Button(self.choise_level, text='Назад в меню', style='menu_buttons.TButton', command=self.controller.open_menu)
        back_button.pack(fill='both', pady=50)

        self.choise_level.pack(fill='both', expand=True)
    def setup_game_frame(self):
        self.clear_frame(self.game)
        self.game.config(bg=game_bg)
        label_style = ttk.Style()
        label_style.configure('game_labels.TLabel', font=('Courier New', 30), foreground=game_text_color,
                              background=game_buttons_bg, anchor="center")
        choise = ttk.Label(self.game, text=self.controller.choisen_level, style='game_labels.TLabel')
        choise.pack(fill='both', pady=40)

        self.input_label = ttk.Label(self.game, text='Жми начать!', style='game_labels.TLabel')
        self.input_label.pack(fill='both', pady=40)
        self.input_entry = ttk.Entry(self.game)
        self.input_entry.pack(fill='both', pady=40)

        button_style = ttk.Style()
        button_style.configure('game_button.TButton', font=('Courier New', 30), foreground=game_text_color,
                              background=game_buttons_bg, anchor="center")
        start_button = ttk.Button(self.game, text='Начать сначала', style='game_button.TButton', command=self.controller.start_game)
        start_button.pack(fill='both', pady=40)

        back_button = ttk.Button(self.game, text='Назад в меню', style='game_button.TButton',
                                 command=self.controller.open_menu)
        back_button.pack(fill='both', pady=20)

        label = ttk.Label(self.game, text='для перехода к следующей строке\nвведите данную строку до конца и нажмите ПРОБЕЛ,\nпроверьте раскладку',
                          style='game_labels.TLabel')
        label.pack(fill='both', pady=20)

        self.game.pack(fill='both', expand=True)

    def setup_add_levels_frame(self):
        self.clear_frame(self.add_levels)
        self.add_levels.config(bg=menu_bg)

        label_style = ttk.Style()
        label_style.configure('add_levels_labels.TLabel', font=('Courier New', 60), foreground=menu_text_color,
                              background=menu_buttons_bg, anchor="center")
        add_levels = ttk.Label(self.add_levels, text='Добавьте свой уровень! \n Выберите ваш файл:', style='add_levels_labels.TLabel')
        add_levels.pack(fill='both', pady=50)

        style = ttk.Style()
        style.configure('add_levels_buttons.TButton', font=('Courier New', 60), foreground=menu_text_color,
                        background=menu_buttons_bg)

        source_button = ttk.Button(self.add_levels, text="Обзор", style='add_levels_buttons.TButton', command=self.controller.browse_source)
        source_button.pack(fill='both', pady=50)

        copy_button = ttk.Button(self.add_levels, text="Добавить уровень", style='add_levels_buttons.TButton', command=self.controller.copy_file)
        copy_button.pack(fill='both', pady=50)

        back_button = ttk.Button(self.add_levels, text='Назад в меню', style='add_levels_buttons.TButton',
                                 command=self.controller.open_menu)
        back_button.pack(fill='both', pady=50)

        self.add_levels.pack(fill='both', expand=True)

    def setup_statistics_frame(self):
        self.clear_frame(self.statistics)
        self.statistics.config(bg=menu_bg)

        label_style = ttk.Style()
        label_style.configure('statics_labels.TLabel', font=('Courier New', 40), foreground=menu_text_color,
                              background=menu_buttons_bg, anchor="center")

        stats = get_stats()

        time = ttk.Label(self.statistics, text=f'Общее время ввода: {int(stats[0])} секунд', style='statics_labels.TLabel')
        time.pack(fill='both', pady=30)
        symbols = ttk.Label(self.statistics, text=f'Общее количество введенных символов: {int(stats[1])}', style='statics_labels.TLabel')
        symbols.pack(fill='both', pady=30)
        mistakes = ttk.Label(self.statistics, text=f'Общее количество ошибок: {int(stats[2])}', style='statics_labels.TLabel')
        mistakes.pack(fill='both', pady=30)
        average = ttk.Label(self.statistics, text=f'Среднее количество сиволов в минуту: {stats[3]:.2f}', style='statics_labels.TLabel')
        average.pack(fill='both', pady=30)
        percentage = ttk.Label(self.statistics, text=f'Процент ошибок: {stats[4]:.2f}', style='statics_labels.TLabel')
        percentage.pack(fill='both', pady=30)

        style = ttk.Style()
        style.configure('statistics_buttons.TButton', font=('Courier New', 40), foreground=menu_text_color,
                        background=menu_buttons_bg)

        back_button = ttk.Button(self.statistics, text='Назад в меню', style='statistics_buttons.TButton',
                                 command=self.controller.open_menu)
        back_button.pack(fill='both', pady=30)

        self.statistics.pack(fill='both', expand=True)

    def get_selected_level(self):
        return self.list.get()

    def clear_frame(self, frame):
        for widget in frame.winfo_children():
            widget.destroy()

def start():
    root = ScreenView()
    root.mainloop()