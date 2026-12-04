from app.models.excecoes import DadoInvalidoError

class Evento:
    def __init__(self, id: int | None, nome: str, data: str, vagas: int):
        self._id = id
        self.nome = nome
        self.data = data
        self.vagas = vagas

    @property
    def id(self) -> int | None:
        return self._id
    
    @property
    def nome(self) -> str:
        return self._nome
    
    @nome.setter
    def nome(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise DadoInvalidoError('O nome do evento não pode ser vazio.')
        self._nome = valor.strip()
    
    @property
    def data(self) -> str:
        return self._data
    
    @data.setter
    def data(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise DadoInvalidoError('A data do evento não pode ser vazia.')
        self._data = valor.strip()
    
    @property
    def vagas(self) -> int:
        return self._vagas
    
    @vagas.setter
    def vagas(self, valor: int) -> None:
        if isinstance(valor, bool) or not isinstance(valor, int) or valor <= 0:
            raise DadoInvalidoError('O número de vagas deve ser um inteiro maior que zero.')
        self._vagas = valor
    
    def to_dict(self) -> dict[str, object]:
        return {'id': self._id, 'nome': self._nome, 'data': self._data, 'vagas': self._vagas}

    def mostrar_evento(self) -> dict[str, object]:
        return self.to_dict()