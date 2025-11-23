from typing import List
from models import Candidato, ResultadoApuracao


def exibir_cabecalho():
    print("\n\n")
    print("=" * 10 + " Eleições Presidenciais 2026 " + "=" * 10)


def exibir_candidatos(candidatos: List[Candidato]):
    print("\nCandidatos:")
    for candidato in candidatos:
        print(candidato)
    print("----------------")
    print("5 - Voto Nulo")
    print("6 - Voto em Branco")
    print("0 - Finalizar votação")


def ler_opcao_voto() -> int:
    entrada = input(
        "\nDigite o número do seu candidato ou 5 para voto nulo, 6 para voto em branco ou 0 para finalizar votação: "
    )
    if not entrada.isnumeric():
        print("\nOpção inválida. Digite apenas números.")
        return -1
    return int(entrada)


def confirmar_voto(mensagem: str) -> bool:
    entrada = input(f"\n{mensagem} (S/N): ").upper()
    if entrada == "S":
        return True
    print("\nVoto cancelado.")
    return False


def exibir_mensagem(mensagem: str):
    print(f"\n{mensagem}")


def exibir_resultados(resultado: dict):
    print("\n")
    print("=" * 10 + " Resultados Apurados - Eleições Presidenciais 2026 " + "=" * 10)
    print("\n")

    print("-" * 10)
    print(f"Votos contabilizados: {resultado['total_votos_contabilizados']}")
    print(
        f"Votos Nulos: {resultado['total_votos_nulos']} - {resultado['percentual_votos_nulos']:.2f}%"
    )
    print(
        f"Votos em Branco: {resultado['total_votos_brancos']} - {resultado['percentual_votos_brancos']:.2f}%"
    )
    print("-" * 10)

    print("Votos por candidato:")
    for item in resultado["votos_por_candidato"]:
        print(f"{item['candidato']}: {item['votos']} votos")

    print("\n")
    print("=" * 10)
    print("Resultado final:")

    status = resultado["status"]
    eleito = resultado["eleito"]

    if status == ResultadoApuracao.CANDIDATO_ELEITO and eleito:
        print(f"Candidato eleito para presidente: {eleito}")
    elif status == ResultadoApuracao.EMPATE:
        print("Empate técnico. Eleição prossegue para próximo turno.")
    elif status == ResultadoApuracao.ANULADA:
        print(
            "Eleição anulada em razão de votos em branco superiores aos votos válidos."
        )
