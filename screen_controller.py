import tkinter as tk
from tkinter import filedialog
from functions import (copy_file_in_directory, read_file_lines,
                       validation_line, update_stats, reset_stats, get_time)
from config import directory

class ScreenController:
    def __init__(self, view):
        self.view = view
        self.time = 0
        self.quantity_of_symbols = 0
        self.quantity_of_mistakes = 0

    def open_choise_level(self):
        self.view.menu.pack_forget()
        self.view.setup_choise_level()

    def open_game(self):
        self.choisen_level = self.view.list.get()
        self.view.choise_level.pack_forget()
        self.view.setup_game_frame()

    def open_add_levels(self):
        self.view.menu.pack_forget()
        self.view.setup_add_levels_frame()

    def open_statistics(self):
        self.view.menu.pack_forget()
        self.view.setup_statistics_frame()

    def open_menu(self):
        self.view.choise_level.pack_forget()
        self.view.game.pack_forget()
        self.view.add_levels.pack_forget()
        self.view.statistics.pack_forget()
        self.view.setup_menu_frame()

    def start_game(self):
        lines_for_writing = read_file_lines(directory + '/' + self.choisen_level)
        i = 0
        start_time = get_time()
        def next_line(event=None):
            nonlocal i
            if i <= len(lines_for_writing):
                if i == 0 or self.view.input_entry.get() == lines_for_writing[i - 1]:
                    if (i == len(lines_for_writing)):
                        i += 1
                        return
                    str = lines_for_writing[i]
                    validate = self.view.game.register(validation_line(str, self))
                    self.view.input_label.configure(text=str)
                    self.view.input_entry.delete(0, tk.END)
                    self.view.input_entry.configure(validate='key', validatecommand=(validate, '%P'))
                    i += 1
            else:
                nonlocal start_time
                self.time += get_time() - start_time
                self.view.input_label.configure(
                    text='Вы прошли весь уровень,\nможете начать новый или сохраниться в главном меню')
                self.view.input_entry.delete(0, tk.END)
                self.view.input_entry.unbind('<space>')

        next_line()
        self.view.input_entry.bind('<space>', next_line)

    def save(self):
        update_stats(self.time, self.quantity_of_symbols, self.quantity_of_mistakes)
        self.time = 0
        self.quantity_of_symbols = 0
        self.quantity_of_mistakes = 0

    def reset(self):
        reset_stats()
        self.time = 0
        self.quantity_of_symbols = 0
        self.quantity_of_mistakes = 0

    def exit(self):
        quit()

    def browse_source(self):
        self.sourse_file = filedialog.askopenfilename()

    def copy_file(self):
        copy_file_in_directory(self.sourse_file, directory)