import tkinter as tk
from tkinter import filedialog, messagebox
import os
import pygame

class Player:
    def __init__(self, root):
        self.root = root
        self.root.title("Музыкальный плеер")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        self.root.minsize(400, 300)
        self.root.maxsize(1200, 900)
        self.root.configure(bg="black") 
        self.root.state("zoomed")        
        self.root.attributes("-topmost", True)
        self.current_file = None

        #Меню
        menubar = tk.Menu(root)
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Добавить...", command=self.add_file,
                              accelerator="Ctrl+A") #Не используется
        file_menu.add_command(label="Выбрать папку...", command=self.choose_dir,
                              accelerator="Ctrl+O")
        file_menu.add_command(label="Обновить", command=self.listbox_update)
        menubar.add_cascade(label="Файл", menu=file_menu)
        root.config(menu=menubar)

        # Горячие клавиши
        root.bind("<Control-a>", lambda e: self.add_file())
        root.bind("<Control-o>", lambda e: self.choose_dir())

        # Левая панель
        left = tk.Frame(root, bg="lightgray", width=400)
        left.pack(side=tk.LEFT, fill=tk.Y)
        tk.Label(left, text="Все треки").pack(pady=5)

        self.listbox = tk.Listbox(left)
        self.listbox.pack(fill=tk.BOTH, expand=True, padx=5)
        self.listbox.get(tk.ACTIVE)

        # Двойной клик — начать воспроизведение
        self.listbox.bind("<Double-Button-1>", lambda e: self.start_to_play())
                
        # Центральная область. Для элементов управления проигрывателем
        self.center = tk.Frame(root, bg="grey")
        self.center.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        tk.Label(self.center, text="Контент").pack()

    def add_file(self):
        #Здесь мужно вставить добавление файла в папку со всей музыкой
        #Пока что это реализовано через добавление музыкального файла в папку с музыкой и её обновление в ручном режиме
        return 0

    def choose_dir(self):
        self.listbox.pack(fill=tk.BOTH, expand=True, padx=5)
        self.listbox.get(tk.ACTIVE)

        self.folder = filedialog.askdirectory(
            title="Выберите папку",
            initialdir=os.path.expanduser("~"),
            parent=root)

        if self.folder:
            print(f"Выбрана папка: {self.folder}")
            for name in os.listdir(self.folder):
                self.listbox.insert(tk.END, name)
        return
    
    #Здесь поставить начало проигрывания
    #Реализация через pygame
    def start_to_play(self): 
        sel = self.listbox.curselection()
        if not sel:
            messagebox.showinfo("Выбор", "Ничего не выбрано", parent=root)
            return
        items = [self.listbox.get(i) for i in sel]
        trek_adress = self.folder + items[0]
        
    
    def listbox_update(self):
        self.listbox.delete(0, tk.END)

        if self.folder:
            print(f"Выбрана папка: {self.folder}")
            for name in os.listdir(self.folder):
                self.listbox.insert(tk.END, name)
    
        

root = tk.Tk()
app = Player(root)

root.mainloop()