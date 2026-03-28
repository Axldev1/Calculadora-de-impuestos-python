import customtkinter as ctk

class calculadora_impuestos:
    def __init__(self):
        self.ventana = ctk.CTk()
        self.ventana.title("Calculadora Impuestos")
        self.ventana.geometry("350x250")
        self.ventana.resizable(width=False, height=False)
        self.ventana.configure(fg_color="#1e1e1e")
        self.padding = {'padx': 20, 'pady': 10}
        self.font = ("Arial", 12)


        # Ingreso
        self.etiqueta_ingreso = ctk.CTkLabel(self.ventana, text="Ingreso:", font=self.font, text_color="#ffffff")
        self.etiqueta_ingreso.grid(row=0, column=0, **self.padding)

        self.entrada_ingreso = ctk.CTkEntry(self.ventana, font=self.font)
        self.entrada_ingreso.grid(row=0, column=1, **self.padding)

        # Porcentaje
        self.etiqueta_porcentaje = ctk.CTkLabel(self.ventana, text="Porcentaje:", font=self.font, text_color="#ffffff")
        self.etiqueta_porcentaje.grid(row=1, column=0, **self.padding)

        self.entrada_porcentaje = ctk.CTkEntry(self.ventana, font=self.font)
        self.entrada_porcentaje.grid(row=1, column=1, **self.padding)

        # Resultado
        self.etiqueta_resultado = ctk.CTkLabel(self.ventana, text="Impuesto:", font=self.font, text_color="#ffffff")
        self.etiqueta_resultado.grid(row=2, column=0, **self.padding)

        self.entrada_resultado = ctk.CTkEntry(self.ventana, font=self.font, state="readonly")
        self.entrada_resultado.grid(row=2, column=1, **self.padding)

        # Valor inicial
        self.entrada_resultado.configure(state="normal")
        self.entrada_resultado.insert(0, "0")
        self.entrada_resultado.configure(state="readonly")

        # Botón
        self.boton_calcular = ctk.CTkButton(self.ventana, text='calcular', font=self.font,
                                            command=self.calcular_impuesto)
        self.boton_calcular.grid(row=3, column=1, **self.padding)

    def actualizar_resultado(self, texto):
        self.entrada_resultado.configure(state="normal")   #e
        self.entrada_resultado.delete(0, "end")
        self.entrada_resultado.insert(0, texto)
        self.entrada_resultado.configure(state="readonly")

    def calcular_impuesto(self):
        self.actualizar_resultado("")
        try:
            ingreso: float = float(self.entrada_ingreso.get())
            porcentaje: float = float(self.entrada_porcentaje.get())
            impuesto = ingreso * (porcentaje / 100)
            self.actualizar_resultado(f'${impuesto:,.2f}')
        except ValueError:
            self.actualizar_resultado('Entrada invalida')

    def ejecutar(self):
        self.ventana.mainloop()


calculadora = calculadora_impuestos()
calculadora.ejecutar()