from app.data.repositorio import Repositorio
from app.models.excecoes import ConflitoError, NaoEncontradoError, DadoInvalidoError
from app.models.participante import TIPOS_PARTICIPANTE, criar_participante


class ParticipanteController:
    def __init__(
        self,
        repo: Repositorio,
        repo_inscricoes: Repositorio | None = None,
    ) -> None:
        self._repo = repo
        self._repo_inscricoes = repo_inscricoes

    def criar(self, dados: dict) -> dict:
        participante = criar_participante(dados)
        if any(
            str(registro.get("email", "")).strip().lower() == participante.email.lower()
            for registro in self._repo.listar()
        ):
            raise ConflitoError(
                f"Já existe participante cadastrado com o e-mail '{participante.email}'."
            )
        return self._repo.salvar(participante.to_dict())

    def listar(self, tipo: str | None = None) -> list[dict]:
        if tipo is not None and tipo not in TIPOS_PARTICIPANTE:
            raise DadoInvalidoError("Tipo de participante inválido.")

        participantes = []
        for registro in self._repo.listar():
            if tipo is None or registro.get("tipo") == tipo:
                participantes.append(criar_participante(registro).to_dict())
        return participantes

    def buscar(self, id: int) -> dict:
        registro = self._repo.buscar_por_id(id)
        if registro is None:
            raise NaoEncontradoError(f"Participante com id {id} não encontrado.")
        return criar_participante(registro).to_dict()

    def atualizar(self, id: int, dados: dict) -> dict:
        registro = self._repo.buscar_por_id(id)
        if registro is None:
            raise NaoEncontradoError(f"Participante com id {id} não encontrado.")

        dados_atualizados = {
            **registro,
            **dados,
            "id": id,
            "tipo": registro["tipo"],
        }
        participante = criar_participante(dados_atualizados)

        if participante.email.lower() != str(registro.get("email", "")).strip().lower() and any(
            outro.get("id") != id
            and str(outro.get("email", "")).strip().lower() == participante.email.lower()
            for outro in self._repo.listar()
        ):
            raise ConflitoError(
                f"Já existe participante cadastrado com o e-mail '{participante.email}'."
            )

        atualizado = self._repo.atualizar(id, participante.to_dict())
        if atualizado is None:
            raise NaoEncontradoError(f"Participante com id {id} não encontrado.")
        return atualizado

    def remover(self, id: int) -> None:
        if self._repo.buscar_por_id(id) is None:
            raise NaoEncontradoError(f"Participante com id {id} não encontrado.")
        if not self._repo.remover(id):
            raise NaoEncontradoError(f"Participante com id {id} não encontrado.")
        if self._repo_inscricoes is not None:
            for inscricao in self._repo_inscricoes.listar():
                if inscricao.get("participante_id") == id and inscricao.get("id") is not None:
                    self._repo_inscricoes.remover(inscricao["id"])
