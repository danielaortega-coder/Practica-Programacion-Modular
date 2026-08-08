"""
Módulo de Interfaz Gráfica (Vista Mejorada)
===========================================
Diseño moderno e interactivo utilizando ttk de Tkinter para la calibración de sensores.
"""

from tkinter import Tk, StringVar, Label, Frame
from tkinter import ttk
import controlador

class AplicacionCalibracion:
    """Clase para construir y gestionar los componentes visuales interactivos de la UI."""
    
    def __init__(self, root: Tk):
        """Inicializa la ventana principal con estilos modernos, eventos y widgets."""
        self.root = root
        self.root.title("Panel de Calibración de Sensor — ULSA")
        self.root.geometry("520x360")
        self.root.resizable(False, False)
        self.root.configure(bg="#1E1E2E")  # Fondo oscuro elegante

        # Paleta de colores
        COLOR_FONDO = "#1E1E2E"
        COLOR_TARJETA = "#2A2A3D"
        COLOR_TEXTO = "#F5F5F7"
        COLOR_INC = "#2ECC71"
        COLOR_INC_HOVER = "#27AE60"
        COLOR_DEC = "#E74C3C"
        COLOR_DEC_HOVER = "#C0392B"

        # Contenedor Principal (Tarjeta)
        tarjeta = Frame(root, bg=COLOR_TARJETA, padx=25, pady=25, highlightbackground="#3A3A52", highlightthickness=1)
        tarjeta.pack(expand=True, fill="both", padx=20, pady=20)

        # Encabezado
        lbl_titulo = Label(
            tarjeta, 
            text="SISTEMA DE CALIBRACIÓN", 
            font=("Segoe UI", 14, "bold"), 
            bg=COLOR_TARJETA, 
            fg=COLOR_TEXTO
        )
        lbl_titulo.pack(pady=(0, 5))

        lbl_subtitulo = Label(
            tarjeta, 
            text="Ajuste de offset para sensores industriales", 
            font=("Segoe UI", 9), 
            bg=COLOR_TARJETA, 
            fg="#A0A0B2"
        )
        lbl_subtitulo.pack(pady=(0, 20))

        # Panel de Controles (Botones y Entrada)
        frame_controles = Frame(tarjeta, bg=COLOR_TARJETA)
        frame_controles.pack(pady=10)

        # Variable observada para estado
        self.var_texto = StringVar(value="0")

        # Entrada de Texto Estilizada
        style = ttk.Style()
        style.theme_use('default')
        style.configure(
            "Custom.TEntry", 
            fieldbackground="#181825", 
            foreground="#FFFFFF", 
            insertcolor="white",
            padding=10
        )

        self.entrada_datos = ttk.Entry(
            frame_controles, 
            textvariable=self.var_texto,
            font=("Segoe UI", 22, "bold"), 
            justify="center", 
            width=8,
            style="Custom.TEntry"
        )

        # Botón Reducir (-1)
        self.btn_reducir = Label(
            frame_controles, 
            text="− 1", 
            font=("Segoe UI", 16, "bold"), 
            bg=COLOR_DEC, 
            fg="white", 
            width=5, 
            height=2, 
            cursor="hand2"
        )
        self.btn_reducir.bind("<Button-1>", lambda e: self._ejecutar_reducir())
        self.btn_reducir.bind("<Enter>", lambda e: self.btn_reducir.configure(bg=COLOR_DEC_HOVER))
        self.btn_reducir.bind("<Leave>", lambda e: self.btn_reducir.configure(bg=COLOR_DEC))

        # Botón Incrementar (+1)
        self.btn_incrementar = Label(
            frame_controles, 
            text="+ 1", 
            font=("Segoe UI", 16, "bold"), 
            bg=COLOR_INC, 
            fg="white", 
            width=5, 
            height=2, 
            cursor="hand2"
        )
        self.btn_incrementar.bind("<Button-1>", lambda e: self._ejecutar_incrementar())
        self.btn_incrementar.bind("<Enter>", lambda e: self.btn_incrementar.configure(bg=COLOR_INC_HOVER))
        self.btn_incrementar.bind("<Leave>", lambda e: self.btn_incrementar.configure(bg=COLOR_INC))

        # Disposición horizontal
        self.btn_reducir.grid(row=0, column=0, padx=10)
        self.entrada_datos.grid(row=0, column=1, padx=10)
        self.btn_incrementar.grid(row=0, column=2, padx=10)

        # Barra de Estado Dinámica
        self.lbl_estado = Label(
            tarjeta, 
            text="🟢 Estado: Sistema listo", 
            font=("Segoe UI", 9, "italic"), 
            bg=COLOR_TARJETA, 
            fg="#89B4FA"
        )
        self.lbl_estado.pack(pady=(20, 0))

        # Teclas rápidas (+ y -)
        self.root.bind('<plus>', lambda e: self._ejecutar_incrementar(e))
        self.root.bind('<minus>', lambda e: self._ejecutar_reducir(e))

    def _ejecutar_incrementar(self, event=None):
        """Ejecuta el incremento y actualiza el mensaje de estado."""
        controlador.incrementar(self.entrada_datos, event)
        self._actualizar_estado()

    def _ejecutar_reducir(self, event=None):
        """Ejecuta la reducción y actualiza el mensaje de estado."""
        controlador.reducir(self.entrada_datos, event)
        self._actualizar_estado()

    def _actualizar_estado(self):
        """Actualiza el texto descriptivo del estado según el valor actual."""
        val = self.entrada_datos.get()
        if "Error" in val:
            self.lbl_estado.config(text="🔴 Estado: Valor inválido detectado", fg="#F38BA8")
        else:
            self.lbl_estado.config(text=f"🟢 Estado: Calibración ajustada a {val} unidades", fg="#A6E3A1")

def iniciar_aplicacion() -> None:
    """Inicia el bucle principal de la aplicación."""
    root = Tk()
    app = AplicacionCalibracion(root)
    root.mainloop()