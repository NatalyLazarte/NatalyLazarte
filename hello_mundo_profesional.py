import tkinter as tk
from tkinter import ttk
from datetime import datetime


class HolaMundoProfesional(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Hola Mundo Profesional")
        self.geometry("760x440")
        self.minsize(680, 400)
        self.configure(bg="#0f172a")

        self._crear_estilos()
        self._construir_interfaz()
        self._actualizar_hora()

    def _crear_estilos(self) -> None:
        style = ttk.Style(self)
        style.theme_use("clam")

        style.configure(
            "Card.TFrame",
            background="#1e293b",
            relief="flat",
        )

        style.configure(
            "Titulo.TLabel",
            background="#1e293b",
            foreground="#f8fafc",
            font=("Segoe UI", 24, "bold"),
        )

        style.configure(
            "Subtitulo.TLabel",
            background="#1e293b",
            foreground="#cbd5e1",
            font=("Segoe UI", 12),
        )

        style.configure(
            "Hora.TLabel",
            background="#1e293b",
            foreground="#38bdf8",
            font=("Consolas", 14, "bold"),
        )

        style.configure(
            "Accent.TButton",
            background="#2563eb",
            foreground="white",
            borderwidth=0,
            focusthickness=3,
            focuscolor="#1d4ed8",
            padding=(20, 12),
            font=("Segoe UI", 11, "bold"),
        )
        style.map(
            "Accent.TButton",
            background=[("active", "#1d4ed8"), ("pressed", "#1e40af")],
            foreground=[("disabled", "#94a3b8")],
        )

    def _construir_interfaz(self) -> None:
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        contenedor = ttk.Frame(self, style="Card.TFrame", padding=28)
        contenedor.grid(sticky="nsew", padx=28, pady=28)
        contenedor.grid_columnconfigure(0, weight=1)

        etiqueta_icono = tk.Label(
            contenedor,
            text="✨",
            bg="#1e293b",
            fg="#38bdf8",
            font=("Segoe UI Emoji", 42),
        )
        etiqueta_icono.grid(row=0, column=0, pady=(0, 8))

        self.etiqueta_titulo = ttk.Label(
            contenedor,
            text="¡Hola Mundo, Laura!",
            style="Titulo.TLabel",
            anchor="center",
        )
        self.etiqueta_titulo.grid(row=1, column=0, pady=(0, 8), sticky="ew")

        self.etiqueta_mensaje = ttk.Label(
            contenedor,
            text=(
                "Bienvenida a tu interfaz profesional en Python.\n"
                "Diseño elegante, limpio y listo para mostrar en tu portafolio."
            ),
            style="Subtitulo.TLabel",
            justify="center",
            anchor="center",
        )
        self.etiqueta_mensaje.grid(row=2, column=0, pady=(0, 20), sticky="ew")

        self.etiqueta_hora = ttk.Label(contenedor, text="", style="Hora.TLabel")
        self.etiqueta_hora.grid(row=3, column=0, pady=(0, 20))

        boton = ttk.Button(
            contenedor,
            text="Mostrar saludo profesional",
            style="Accent.TButton",
            command=self._mostrar_saludo,
        )
        boton.grid(row=4, column=0)

        pie = ttk.Label(
            contenedor,
            text="Hecho con Python + Tkinter",
            style="Subtitulo.TLabel",
        )
        pie.grid(row=5, column=0, pady=(20, 0))

    def _mostrar_saludo(self) -> None:
        self.etiqueta_titulo.config(text="¡Hola Mundo! 👩‍💻")
        self.etiqueta_mensaje.config(
            text=(
                "Tu aplicación está ejecutándose correctamente.\n"
                "Una interfaz moderna para una profesional moderna."
            )
        )

    def _actualizar_hora(self) -> None:
        ahora = datetime.now().strftime("%d/%m/%Y  •  %H:%M:%S")
        self.etiqueta_hora.config(text=f"Hora local: {ahora}")
        self.after(1000, self._actualizar_hora)


if __name__ == "__main__":
    app = HolaMundoProfesional()
    app.mainloop()
