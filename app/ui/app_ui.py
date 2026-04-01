import tkinter as tk

class AppUI:
    def __init__(self, simulador):
        self.simulador = simulador

        self.root = tk.Tk()
        self.root.title("Simulador Financiero")

        self.ingresos = tk.Entry(self.root)
        self.ingresos.pack()

        self.gastos = tk.Entry(self.root)
        self.gastos.pack()

        self.tasa = tk.Entry(self.root)
        self.tasa.pack()

        self.años = tk.Entry(self.root)
        self.años.pack()

        self.resultado_label = tk.Label(self.root, text="")
        self.resultado_label.pack()

        self.cache_label = tk.Label(self.root, text="")
        self.cache_label.pack()

        btn = tk.Button(self.root, text="Calcular", command=self.calcular)
        btn.pack()

    def calcular(self):
        from models.simulacion import Simulacion

        sim = Simulacion(
            float(self.ingresos.get()),
            float(self.gastos.get()),
            float(self.tasa.get()),
            int(self.años.get())
        )

        resultado, cacheado = self.simulador.calcular(sim)

        self.resultado_label.config(text=f"Resultado: {resultado}")
        self.cache_label.config(
            text="⚡ Desde cache" if cacheado else "🧮 Calculado"
        )

    def run(self):
        self.root.mainloop()