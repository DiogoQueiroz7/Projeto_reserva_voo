import tkinter as tk
from tkinter import ttk, messagebox
from controller import FlightOperator

class FlightApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Companhia Aérea")
        self.root.geometry("900x600")

        # Instantiate the controller
        self.operator = FlightOperator("IFMS AirLines Group ")

        # Create main frames
        self.main_frame = ttk.Frame(self.root, padding="10")
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        # Create Treeview for flight list
        self.create_flight_list_widgets()

        # Create buttons for actions
        self.create_action_buttons()

        # Populate the flight list
        self.populate_flight_list()

    def create_flight_list_widgets(self):
        """Creates the Treeview for displaying flights."""
        flight_frame = ttk.LabelFrame(self.main_frame, text="Voos Programados")
        flight_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Treeview
        self.flight_tree = ttk.Treeview(
            flight_frame,
            columns=("Code", "Origin", "Destination", "Departure"),
            show="headings"
        )
        self.flight_tree.heading("Code", text="Código")
        self.flight_tree.heading("Origin", text="Origem")
        self.flight_tree.heading("Destination", text="Destino")
        self.flight_tree.heading("Departure", text="Partida")

        self.flight_tree.column("Code", width=100, anchor=tk.W)
        self.flight_tree.column("Origin", width=200, anchor=tk.W)
        self.flight_tree.column("Destination", width=200, anchor=tk.W)
        self.flight_tree.column("Departure", width=150, anchor=tk.W)

        self.flight_tree.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

    def create_action_buttons(self):
        """Creates the buttons for user actions."""
        actions_frame = ttk.Frame(self.main_frame)
        actions_frame.pack(fill=tk.X, padx=5, pady=5)

        # Button definitions
        (ttk.Button(actions_frame, text="Ver Passageiros", command=self.show_passengers)
         .pack(side=tk.LEFT, padx=5))
        (ttk.Button(actions_frame, text="Ver Tripulação", command=self.show_crew)
         .pack(side=tk.LEFT, padx=5))
        (ttk.Button(actions_frame, text="Ver Detalhes do Avião", command=self.show_airplane_details)
         .pack(side=tk.LEFT, padx=5))

        # Search functionality widgets
        search_frame = ttk.LabelFrame(self.main_frame, text="Buscar Reserva")
        search_frame.pack(fill=tk.X, padx=5, pady=10)

        ttk.Label(search_frame, text="Código do Voo:").pack(side=tk.LEFT, padx=(10, 5), pady=5)
        self.flight_code_entry = ttk.Entry(search_frame)
        self.flight_code_entry.pack(side=tk.LEFT, padx=5, pady=5, fill=tk.X, expand=True)

        ttk.Label(search_frame, text="Localizador:").pack(side=tk.LEFT, padx=(10, 5), pady=5)
        self.locator_code_entry = ttk.Entry(search_frame)
        self.locator_code_entry.pack(side=tk.LEFT, padx=5, pady=5, fill=tk.X, expand=True)

        (ttk.Button(search_frame, text="Buscar Cliente", command=self.search_for_customer)
         .pack(side=tk.LEFT, padx=10, pady=5))


    def populate_flight_list(self):
        """Populates the Treeview with flight data."""
        # Clear existing items
        for item in self.flight_tree.get_children():
            self.flight_tree.delete(item)

        # Insert new items from the operator
        for flight in self.operator.flights.values():
            departure_str = flight.departure_time.strftime("%d/%m/%Y às %H:%M")
            self.flight_tree.insert(
                "",
                tk.END,
                values=(flight.code, flight.origin, flight.destination, departure_str)
            )

    def get_selected_flight(self):
        """Gets the selected flight from the Treeview and returns the Flight object."""
        selected_item = self.flight_tree.focus()
        if not selected_item:
            messagebox.showerror("Erro", "Nenhum voo selecionado.")
            return None

        flight_code = self.flight_tree.item(selected_item)['values'][0]
        flight = self.operator.find_flight(flight_code)
        return flight

    def show_passengers(self):
        """Displays the passengers of the selected flight in a new window."""
        flight = self.get_selected_flight()
        if not flight:
            return

        win = tk.Toplevel(self.root)
        win.title(f"Passageiros do Voo {flight.code}")
        win.geometry("700x400")

        tree = ttk.Treeview(win, columns=("Seat", "Name", "CPF", "Email"), show="headings")
        tree.heading("Seat", text="Assento")
        tree.heading("Name", text="Nome")
        tree.heading("CPF",text="CPF")
        tree.heading("Email", text="E-mail")
        tree.column("Seat", width=60)
        tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        if flight.reservation:
            reservations = sorted(flight.reservation.values(), key=lambda r: r.seat_number)
            for r in reservations:
                c = r.customer
                tree.insert("", tk.END, values=(r.seat_number, c.name, c.show_cpf, c.email))
        else:
            tree.insert("", tk.END, values=("", "Nenhum passageiro neste voo.", "", ""))

    def show_crew(self):
        """Displays the crew of the selected flight in a new window."""
        flight = self.get_selected_flight()
        if not flight:
            return

        win = tk.Toplevel(self.root)
        win.title(f"Tripulação do Voo {flight.code}")
        win.geometry("500x300")

        tree = ttk.Treeview(win, columns=("Name", "Role"), show="headings")
        tree.heading("Name", text="Nome")
        tree.heading("Role", text="Função")
        tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        if flight.crew:
            for crewman in flight.crew:
                tree.insert("", tk.END, values=(crewman.name, crewman.role))
        else:
            tree.insert("", tk.END, values=("Nenhuma tripulação atribuída.", ""))

    def show_airplane_details(self):
        """Displays the details of the airplane for the selected flight."""
        flight = self.get_selected_flight()
        if not flight:
            return

        airplane = flight.airplane
        details = (
            f"Modelo: {airplane.model}\n"
            f"Fabricante: {airplane.fabricator}\n"
            f"Registro: {airplane.register}\n"
            f"Capacidade: {airplane.capacity} passageiros"
        )
        messagebox.showinfo(f"Detalhes do Avião (Voo {flight.code})", details)

    def search_for_customer(self):
        """Searches for a customer by flight code and reservation locator."""
        flight_code = self.flight_code_entry.get().strip().upper()
        locator_code = self.locator_code_entry.get().strip().lower()

        if not flight_code or not locator_code:
            messagebox.showerror("Erro", "Por favor, preencha o código do voo e o localizador.")
            return

        flight = self.operator.find_flight(flight_code)
        if not flight:
            messagebox.showerror("Erro", f"Voo com código '{flight_code}' não encontrado.")
            return

        found_customer = None
        for reservation in flight.reservation.values():
            if reservation.locator.lower() == locator_code:
                found_customer = reservation.customer
                break

        if found_customer:
            customer_details = (
                f"Cliente Encontrado!\n\n"
                f"Nome: {found_customer.name}\n"
                f"CPF: {found_customer.show_cpf}\n"
                f"Email: {found_customer.email}"
            )
            messagebox.showinfo("Busca de Cliente", customer_details)
        else:
            messagebox.showwarning("Busca de Cliente", f"Nenhuma reserva com o localizador '{locator_code}' encontrada no voo {flight_code}.")


if __name__ == "__main__":
    root = tk.Tk()
    app = FlightApp(root)
    root.mainloop()
