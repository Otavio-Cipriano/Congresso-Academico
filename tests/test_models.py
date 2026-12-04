import json

import pytest

from app.models.evento import Evento
from app.models.excecoes import DadoInvalidoError
from app.models.inscricao import Inscricao
from app.models.participante import (
    Estudante, Palestrante, Participante, Profissional, criar_participante,
)


def test_participante_abstrato_nao_instancia():
    with pytest.raises(TypeError):
        Participante(None, "Ana", "ana@x.com")


def test_rn01_valores_polimorficos():
    assert Estudante(1, "Ana", "a@x.com", "123").valor_inscricao() == 80.0
    assert Profissional(2, "Bia", "b@x.com").valor_inscricao() == 200.0
    assert Palestrante(3, "Caio", "c@x.com").valor_inscricao() == 0.0


def test_participante_to_dict_e_serializavel_com_id_e_tipo():
    estudante = Estudante(1, "Ana", "a@x.com", "123")
    profissional = Profissional(2, "Bia", "b@x.com")

    dados_estudante = estudante.to_dict()
    dados_profissional = profissional.to_dict()

    assert dados_estudante["id"] == 1
    assert dados_estudante["tipo"] == "estudante"
    assert dados_estudante["ra"] == "123"
    assert dados_profissional["id"] == 2
    assert dados_profissional["tipo"] == "profissional"
    assert json.loads(json.dumps(dados_estudante)) == dados_estudante
    assert json.loads(json.dumps(dados_profissional)) == dados_profissional


@pytest.mark.parametrize("ra", ["", "   ", None])
def test_rn02_estudante_exige_ra(ra):
    with pytest.raises(DadoInvalidoError):
        Estudante(1, "Ana", "a@x.com", ra)


@pytest.mark.parametrize("vagas", [0, -5, "10", None, True])
def test_rn03_evento_exige_vagas_positivas(vagas):
    with pytest.raises(DadoInvalidoError):
        Evento(1, "Congresso", "2026-12-10", vagas)


def test_rn05_nome_e_email_validos():
    with pytest.raises(DadoInvalidoError):
        Profissional(1, "", "a@x.com")
    with pytest.raises(DadoInvalidoError):
        Profissional(1, "Bia", "sem-arroba")


def test_criar_participante_tipo_invalido():
    with pytest.raises(DadoInvalidoError):
        criar_participante({"tipo": "visitante", "nome": "X", "email": "x@x.com"})


def test_inscricao_valor_polimorfico():
    evento = Evento(1, "Congresso", "2026-12-10", 50)
    estudante = Estudante(1, "Ana", "a@x.com", "123")
    palestrante = Palestrante(2, "Caio", "c@x.com")

    inscricao_estudante = Inscricao(1, estudante, evento)
    inscricao_palestrante = Inscricao(2, palestrante, evento)

    assert inscricao_estudante.valor() == 80.0
    assert inscricao_palestrante.valor() == 0.0
    assert inscricao_estudante.participante is estudante
    assert inscricao_estudante.evento is evento
    assert inscricao_estudante.to_dict() == {
        "id": 1,
        "participante_id": 1,
        "evento_id": 1,
        "valor": 80.0,
    }


def test_evento_exige_nome_e_data_nao_vazios():
    with pytest.raises(DadoInvalidoError):
        Evento(1, "   ", "2026-12-10", 10)
    with pytest.raises(DadoInvalidoError):
        Evento(1, "Congresso", "", 10)
