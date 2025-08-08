import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from controller import FlightOperator

class FlightApp:
    def __init__(self, root):
        self.operator = FlightOperator("IFMS AirLines Group")
        self.root = root
        self.root.title(f"Sistema da {self.operator.name}")
        self.root.geometry("800x600")

        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Button frame
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(side=tk.LEFT, fill=tk.Y, padx=10)

        # Buttons
        ttk.Button(button_frame, text="Listar Voos", command=self.list_flights).pack(fill=tk.X, pady=5)
        ttk.Button(button_frame, text="Passageiros de um Voo", command=self.show_passengers).pack(fill=tk.X, pady=5)
        ttk.Button(button_frame, text="Tripulação de um Voo", command=self.show_crew).pack(fill=tk.X, pady=5)
        ttk.Button(button_frame, text="Dados do Avião de um Voo", command=self.show_airplane_data).pack(fill=tk.X, pady=5)
        ttk.Button(button_frame, text="Consultar Cliente por Reserva", command=self.find_customer_by_reservation).pack(fill=tk.X, pady=5)

        # Display frame
        self.display_frame = ttk.Frame(main_frame, padding="10")
        self.display_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        self.text_display = tk.Text(self.display_frame, wrap=tk.WORD, state=tk.DISABLED)
        self.text_display.pack(fill=tk.BOTH, expand=True)

    def _display_data(self, title, data):
        self.text_display.config(state=tk.NORMAL)
        self.text_display.delete('1.0', tk.END)
        self.text_display.insert(tk.END, f"--- {title} ---\n\n")
        if data:
            if isinstance(data, list):
                for item in data:
                    self.text_display.insert(tk.END, f"{item}\n")
            else:
                self.text_display.insert(tk.END, str(data))
        else:
            self.text_display.insert(tk.END, "Nenhuma informação para exibir.")
        self.text_display.config(state=tk.DISABLED)

    def list_flights(self):
        flights_data = []
        if not self.operator.flights:
            flights_data.append("Nenhum voo programado.")
        else:
            for flight in self.operator.flights.values():
                departure_str = flight.departure_time.strftime("%d/%m/%Y às %H:%M")
                flights_data.append(f"Voo {flight.code}: {flight.origin} -> {flight.destination} | Partida: {departure_str} | {len(flight.reservation)} passageiros")
        self._display_data("Voos Programados", flights_data)

    def show_passengers(self):
        code = simpledialog.askstring("Código do Voo", "Digite o código do voo:", parent=self.root)
        if code:
            flight = self.operator.find_flight(code.upper())
            if flight:
                passengers = flight.get_passengers(10)
                self._display_data(f"Passageiros do Voo {flight.code}", passengers)
            else:
                messagebox.showerror("Erro", "Voo não encontrado.")

    def show_crew(self):
        code = simpledialog.askstring("Código do Voo", "Digite o código do voo:", parent=self.root)
        if code:
            flight = self.operator.find_flight(code.upper())
            if flight:
                crew = flight.get_crew()
                self._display_data(f"Tripulação do Voo {flight.code}", crew)
            else:
                messagebox.showerror("Erro", "Voo não encontrado.")

    def show_airplane_data(self):
        code = simpledialog.askstring("Código do Voo", "Digite o código do voo:", parent=self.root)
        if code:
            flight = self.operator.find_flight(code.upper())
            if flight:
                airplane_data = str(flight.airplane)
                self._display_data(f"Dados do Avião do Voo {flight.code}", airplane_data)
            else:
                messagebox.showerror("Erro", "Voo não encontrado.")

    def find_customer_by_reservation(self):
        flight_code = simpledialog.askstring("Código do Voo", "Digite o código do voo da reserva:", parent=self.root)
        if not flight_code:
            return

        flight = self.operator.find_flight(flight_code.upper())
        if not flight:
            messagebox.showerror("Erro", "Voo não encontrado.")
            return

        locator_code = simpledialog.askstring("Código da Reserva", "Digite o CÓDIGO da reserva:", parent=self.root)
        if not locator_code:
            return

        found_customer = None
        for reservation in flight.reservation.values():
            if reservation.locator.lower() == locator_code.lower():
                found_customer = reservation.customer
                break

        if found_customer:
            customer_data = [
                f"Nome: {found_customer.name}",
                f"CPF: {found_customer.show_cpf}",
                f"E-mail: {found_customer.email}"
            ]
            self._display_data("Dados do Cliente da Reserva", customer_data)
        else:
            messagebox.showinfo("Informação", "Reserva não encontrada neste voo.")

def main_gui():
    root = tk.Tk()
    app = FlightApp(root)
    root.mainloop()
