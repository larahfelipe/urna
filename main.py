from typing import List
from models import Candidato
from urna import UrnaEleitoral
import interface

if __name__ == "__main__":
    candidatos_presidenciais: List[Candidato] = [
        Candidato(1, "Luis Inácio Lula da Silva", "PT"),
        Candidato(2, "Ronaldo Caiado", "União Brasil"),
        Candidato(3, "Romeu Zema", "Novo"),
        Candidato(4, "Eduardo Leite", "PSD"),
    ]

    urna = UrnaEleitoral(candidatos_presidenciais)

    while True:
        interface.exibir_cabecalho()
        interface.exibir_candidatos(candidatos_presidenciais)

        opcao_selecionada = interface.ler_opcao_voto()

        if opcao_selecionada == 0:
            interface.exibir_mensagem("Votação finalizada.")
            break

        elif opcao_selecionada == 5:
            if interface.confirmar_voto("Confirma o Voto Nulo?"):
                urna.registrar_voto_nulo()
                interface.exibir_mensagem("Voto Nulo registrado com sucesso.")

        elif opcao_selecionada == 6:
            if interface.confirmar_voto("Confirma o Voto em Branco?"):
                urna.registrar_voto_branco()
                interface.exibir_mensagem("Voto em Branco registrado com sucesso.")

        elif opcao_selecionada != -1:  # -1 é retornado quando a entrada não é numérica
            candidato_selecionado = urna.get_candidato_by_id(opcao_selecionada)

            if candidato_selecionado:
                if interface.confirmar_voto(
                    f"Confirma o voto para {candidato_selecionado.nome_candidato} ({candidato_selecionado.nome_partido})?"
                ):
                    urna.registrar_voto_candidato(candidato_selecionado.id_candidato)
                    interface.exibir_mensagem(
                        f"Voto registrado com sucesso para {candidato_selecionado.nome_candidato} ({candidato_selecionado.nome_partido})."
                    )
            else:
                interface.exibir_mensagem("Opção inválida.")

    if urna.get_total_votos_contabilizados() > 0:
        resultado = urna.apurar_votos()
        interface.exibir_resultados(resultado)
    else:
        interface.exibir_mensagem("Nenhum voto registrado.")
