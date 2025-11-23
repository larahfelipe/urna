from models import Candidato, ResultadoApuracao
from urna import UrnaEleitoral


def test_urna():
    candidatos = [
        Candidato(1, "Candidato A", "Partido A"),
        Candidato(2, "Candidato B", "Partido B"),
    ]

    urna = UrnaEleitoral(candidatos)

    # Teste situação de votação simples
    urna.registrar_voto_candidato(1)
    urna.registrar_voto_candidato(1)
    urna.registrar_voto_candidato(2)
    urna.registrar_voto_nulo()
    urna.registrar_voto_branco()

    assert urna.get_total_votos_contabilizados() == 5
    assert urna.get_total_votos_validos() == 3
    assert urna.get_total_votos_candidato(1) == 2
    assert urna.get_total_votos_candidato(2) == 1
    assert urna.votos_nulos == 1
    assert urna.votos_brancos == 1

    resultado = urna.apurar_votos()
    assert resultado["status"] == ResultadoApuracao.CANDIDATO_ELEITO
    assert resultado["eleito"].id_candidato == 1

    print("Teste situação de votação simples: SUCESSO")

    # Teste situação de empate
    urna = UrnaEleitoral(candidatos)
    urna.registrar_voto_candidato(1)
    urna.registrar_voto_candidato(2)

    resultado = urna.apurar_votos()
    assert resultado["status"] == ResultadoApuracao.EMPATE
    assert resultado["eleito"] is None

    print("Teste situação de empate: SUCESSO")

    # Teste situação de anulação por brancos
    urna = UrnaEleitoral(candidatos)
    urna.registrar_voto_candidato(1)
    urna.registrar_voto_branco()
    urna.registrar_voto_branco()

    resultado = urna.apurar_votos()
    assert resultado["status"] == ResultadoApuracao.ANULADA
    assert resultado["eleito"] is None

    print("Teste situação de anulação por brancos: SUCESSO")

    print("\nTodos os testes passaram!")


if __name__ == "__main__":
    test_urna()
