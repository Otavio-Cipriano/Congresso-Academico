from abc import ABC, abstractmethod 
from app.models.excecoes import DadoInvalidoError

class Participante(ABC):
    TIPO: str = ""
    
    def __init__(self, id:int | None, nome: str, email:str):
        self._id = id
        self.nome = nome
        self.email = email
    
    @property
    def id(self) -> int | None:
        return self._id
    
    @property
    def nome(self) -> str:
        return self._nome
    
    @nome.setter
    def nome(self, valor:str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise DadoInvalidoError('O nome não pode ser vazio.')
        self._nome = valor.strip()
    
    @property
    def email(self) -> str:
        return self._email
    
    @email.setter
    def email(self, valor:str) -> None:
        if not isinstance(valor, str) or not valor.strip() or '@' not in valor:
            raise DadoInvalidoError('Email deve conter "@".')
        self._email = valor.strip()
        
    @abstractmethod 
    def valor_inscricao(self) -> float:
        ... 
    
    def to_dict(self) -> dict[str, object]:
        return {
            'id': self._id,
            'tipo': self.TIPO,
            'nome': self._nome,
            'email': self._email,
            'valor_inscricao': self.valor_inscricao(),
        }
    
class Estudante(Participante):
    TIPO = 'estudante'
    VALOR_INSCRICAO = 80.0
    
    def __init__(self, id: int | None, nome: str, email: str, ra:str):
        super().__init__(id, nome, email)
        self.ra = ra
        
    @property
    def ra(self) -> str:
            return self._ra
        
    @ra.setter
    def ra(self, valor: str) -> None:
        if valor is None or not isinstance(valor, str) or valor.strip() == "":
            raise DadoInvalidoError('RA do Estudante não pode ser vazio.')
        self._ra = valor.strip()
            
    def valor_inscricao(self) -> float:
        return self.VALOR_INSCRICAO
        
        
    def to_dict(self) -> dict[str, object]:
        dados = super().to_dict()
        dados['ra'] = self._ra
        return dados

class Profissional(Participante):
    TIPO = 'profissional'
    VALOR_INSCRICAO = 200.0

    def __init__(self, id: int | None, nome: str, email: str):
        super().__init__(id, nome, email)
    
    def valor_inscricao(self) -> float:
        return self.VALOR_INSCRICAO
     
class Palestrante(Participante):
    TIPO = 'palestrante'
    VALOR_INSCRICAO = 0.0

    def __init__(self, id: int | None, nome: str, email: str):
        super().__init__(id, nome, email)
    
    def valor_inscricao(self) -> float:
        return self.VALOR_INSCRICAO

TIPOS_PARTICIPANTE = {
    'estudante': Estudante,
    'profissional': Profissional,
    'palestrante': Palestrante,
}

def criar_participante(dados: dict) -> Participante:
    classe = TIPOS_PARTICIPANTE.get(dados.get('tipo'))
    if classe is None:
        raise DadoInvalidoError('Tipo de participante inválido.')
    if classe is Estudante:
         return Estudante(dados.get('id'), dados.get('nome'), dados.get('email'), dados.get('ra'))
    return classe(dados.get('id'), dados.get('nome'), dados.get('email'))