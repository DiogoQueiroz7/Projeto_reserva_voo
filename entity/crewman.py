from datetime import date
from .interface import Person
from .exceptions import InvalidJobError

class Crewman(Person):
    '''
    classe que representa os triuplantes de um voo, herdando da classe Person
    '''

    VALID_JOBS = ["Piloto", "Copiloto", "Comissário"]

    def __init__(self, name: str, cpf: str, date_of_birth: date, email: str, job: str):
        super().__init__(name, cpf, date_of_birth, email) 
        self._job = job

    def _validate_job(self, job: str):
        if job not in self.VALID_JOBS:
            raise InvalidJobError(job)
        return job
    
    @property
    def job(self):
        '''
        retorna um cargo para o tripulante
        '''
        return self._job
    
    def introduce(self):
        '''
        retorna a apresentação escrita do tripulante 
        '''
        return f"{self.job}: {self.name}"