import tkinter as tk
import winsound

MORSE = {
    'A': '.-', 'B': '-...', 'C': '-.-.',
    'D': '-..', 'E': '.', 'F': '..-.',
    'G': '--.', 'H': '....', 'I': '..',
    'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---',
    'P': '.--.', 'Q': '--.-', 'R': '.-.',
    'S': '...', 'T': '-', 'U': '..-',
    'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..'
}

class MorseApp:

    def __init__(self, root):

        self.root = root
        self.root.title("Simulador Morse")

        self.entrada = tk.Entry(root, width=40)
        self.entrada.pack(pady=10)

        self.btn = tk.Button(
            root,
            text="Transmitir",
            command=self.transmitir
        )
        self.btn.pack()

        self.estado = tk.Label(root, text="Listo")
        self.estado.pack()

        self.canvas = tk.Canvas(
            root,
            width=900,
            height=300,
            bg="black"
        )
        self.canvas.pack(pady=10)

        self.luz = self.canvas.create_oval(
            20, 20, 120, 120,
            fill="gray",
            outline="white",
            width=3
        )

        self.x = 150
        self.base = 220
        self.alto = 120

    def texto_a_morse(self, texto):

        resultado = []

        for letra in texto.upper():

            if letra == " ":
                resultado.append("/")

            elif letra in MORSE:
                resultado.append(MORSE[letra])

        return " ".join(resultado)

    def encender(self):

        self.canvas.itemconfig(
            self.luz,
            fill="red"
        )

        self.root.update_idletasks()
        self.root.update()

    def apagar(self):

        self.canvas.itemconfig(
            self.luz,
            fill="gray"
        )

        self.root.update_idletasks()
        self.root.update()

    def pulso(self, ancho, tiempo):

        self.encender()

        self.canvas.create_line(
            self.x,
            self.base,
            self.x,
            self.alto,
            fill="lime",
            width=2
        )

        self.canvas.create_line(
            self.x,
            self.alto,
            self.x + ancho,
            self.alto,
            fill="lime",
            width=3
        )

        self.root.update()

        winsound.Beep(800, tiempo)

        self.x += ancho

        self.canvas.create_line(
            self.x,
            self.alto,
            self.x,
            self.base,
            fill="lime",
            width=2
        )

        self.apagar()

        self.root.after(50)

    def silencio(self, ancho):

        self.canvas.create_line(
            self.x,
            self.base,
            self.x + ancho,
            self.base,
            fill="lime",
            width=2
        )

        self.x += ancho

        self.root.update()

    def transmitir(self):

        self.canvas.delete("all")

        self.luz = self.canvas.create_oval(
            20, 20, 120, 120,
            fill="gray",
            outline="white",
            width=3
        )

        self.x = 150

        morse = self.texto_a_morse(
            self.entrada.get()
        )

        for simbolo in morse:

            self.estado.config(
                text=f"Transmitiendo: {simbolo}"
            )

            self.root.update()

            if simbolo == ".":

                self.pulso(
                    ancho=20,
                    tiempo=100
                )

                self.silencio(10)

            elif simbolo == "-":

                self.pulso(
                    ancho=60,
                    tiempo=300
                )

                self.silencio(10)

            elif simbolo == " ":

                self.silencio(40)

            elif simbolo == "/":

                self.silencio(100)

        self.estado.config(text="Finalizado")

root = tk.Tk()
app = MorseApp(root)
root.mainloop()
