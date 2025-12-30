# ui/main_window.py
import tkinter as tk

class MainWindow(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        self.create_widgets()

    def create_widgets(self):
        # Aquí puedes agregar los widgets de la ventana principal
        self.label = tk.Label(self, text="Bienvenido al Sistema de Óptica")
        self.label.pack()

        self.quit_button = tk.Button(self, text="Salir", command=self.master.quit)
        self.quit_button.pack()

if __name__ == "__main__":
    root = tk.Tk()
    app = MainWindow(master=root)
    app.pack()
    root.mainloop()
