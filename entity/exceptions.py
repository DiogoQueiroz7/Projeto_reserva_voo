class AirlineExceptions(Exception):
    pass

class InvalidDataError(AirlineExceptions):
    pass

class InvalidEmailError(InvalidDataError):
    def __init__(self, email):
        super().__init__(f'[ERRO] O Email {email} que foi fernecido, é inválido. Verifique por favor!')

class InvalidCpfError(InvalidDataError):
    def __init__(self, cpf):
        super().__init__(f'[ERRO] O CPF {cpf} que foi fernecido, é invalido. Verifique por favor!')

class InvalidNameError(InvalidDataError):
    def __init__(self, name):
        super().__init__(f'[ERRO] O Nome {name} que foi fornecido, é muito curto ou inválido. Verifique por favor!')

class InvalidFlightCodeError(InvalidDataError):
    def __init__(self, code):
        super().__init__(f"[ERRO] O código de voo '{code}' é inválido. O padrão deve ser XX-0000 (Ex: LA-3100).")

class InvalidRegisterError(InvalidDataError):
    def __init__(self, register):
        super().__init__(f"[ERRO] O registro da aeronave '{register}' é inválido. Deve ter pelo menos 5 caracteres e conter hífen (Ex: PR-BJB).")

class InvalidJobError(InvalidDataError):
    def __init__(self, job):
        super().__init__(f"[ERRO] O cargo '{job}' não existe. Cargos válidos: Piloto, Copiloto, Comissário.")

class InvalidOperationError(AirlineExceptions):
    pass

class InvalidSeatError(InvalidOperationError):
    def __init__(self, seat, max_capacity):
        self.seat = seat
        self.max_capacity = max_capacity
        super().__init__(f"[Erro] Assento {seat} não existe. O avião possui apenas {max_capacity} lugares.")

class SeatOcupiedError(InvalidOperationError):
    def __init__(self, seat):
        super().__init__(f"[ERRO] O assento {seat} já está ocupado.")

class FlightNotFoundError(InvalidOperationError):
    def __init__(self, code):
        super().__init__(f"[ERRO] Não foi possível encontrar o voo com código '{code}'.")

class FlightNotFoundError(InvalidOperationError):
    def __init__(self, code):
        super().__init__(f"[ERRO] Não foi possível encontrar o voo com código '{code}'.")