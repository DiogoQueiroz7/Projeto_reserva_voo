from abc import ABC, abstractmethod
from datetime import date
from .exceptions import InvalidEmailError, InvalidNameError
class Person(ABC):
    '''
    Classe abstrada, que define os padrões/contrato para todos os usuários do sistema
    '''
    def __init__(self, name: str, cpf: str, date_of_birth: date, email: str):
        self._name = name
        self._cpf = cpf
        self._date_of_birth = date_of_birth
        self.email = email

    @property
    def name(self):
        ''' 
        usado para retornar o nome dos usuários'
        '''
        return self._name 
    
    @name.setter
    def name(self, value):
        if not isinstance(value, str) or len(value.strip()) < 3:
            raise InvalidNameError(value)
        self._name = value

    @property
    def cpf(self):
        '''
        usado para retornar o cpf dos usuários
        '''
        return self._cpf
    
    @property
    def show_cpf(self):
        """
        Retorna uma versão dividida do CPF para mostrar os dados no sistema .
        """
        partes = self._cpf.replace('-', '.').split('.')
        if len(partes) == 4:
            cpf_mascarado = f"***.{partes[1]}.{partes[2]}-**"
            return cpf_mascarado     
        return "CPF Inválido"

    @property
    def date_of_birth(self):
        '''
        usasdo apra retornar a data de aniversário dos usuários
        '''
        return self._date_of_birth

    @property
    def email(self):
        '''usado para retornar um email'''
        return self._email

    @email.setter
    def email(self, new_email: str):
        '''
        faz a validação do email e retorna um erro se ele não estiver nos padrões de email
        '''
        if isinstance(new_email, str) and "@" in new_email and "." in new_email:
            self._email = new_email
        else:
            raise InvalidEmailError(new_email)
    
