from typing import List, Optional, Dict, Any
from models import Candidato, ResultadoApuracao


class UrnaEleitoral:
    def __init__(self, candidatos: List[Candidato]):
        self.candidatos: List[Candidato] = candidatos
        self.votos_validos: List[int] = []
        self.votos_nulos: int = 0
        self.votos_brancos: int = 0

    def get_candidatos(self) -> List[Candidato]:
        return self.candidatos

    def get_candidato_by_id(self, id_candidato: int) -> Optional[Candidato]:
        return next(
            (c for c in self.candidatos if c.id_candidato == id_candidato), None
        )

    def registrar_voto_candidato(self, id_candidato: int):
        self.votos_validos.append(id_candidato)

    def registrar_voto_nulo(self):
        self.votos_nulos += 1

    def registrar_voto_branco(self):
        self.votos_brancos += 1

    def get_total_votos_contabilizados(self) -> int:
        return len(self.votos_validos) + self.votos_nulos + self.votos_brancos

    def get_total_votos_validos(self) -> int:
        return len(self.votos_validos)

    def get_total_votos_candidato(self, id_candidato: int) -> int:
        return self.votos_validos.count(id_candidato)

    def get_percentual_votos_validos(self) -> float:
        total = self.get_total_votos_contabilizados()
        return (self.get_total_votos_validos() * 100 / total) if total > 0 else 0.0

    def get_percentual_votos_nulos(self) -> float:
        total = self.get_total_votos_contabilizados()
        return (self.votos_nulos * 100 / total) if total > 0 else 0.0

    def get_percentual_votos_brancos(self) -> float:
        total = self.get_total_votos_contabilizados()
        return (self.votos_brancos * 100 / total) if total > 0 else 0.0

    def apurar_votos(self) -> Dict[str, Any]:
        resultado = {
            "total_votos_contabilizados": self.get_total_votos_contabilizados(),
            "total_votos_validos": self.get_total_votos_validos(),
            "total_votos_nulos": self.votos_nulos,
            "total_votos_brancos": self.votos_brancos,
            "percentual_votos_nulos": self.get_percentual_votos_nulos(),
            "percentual_votos_brancos": self.get_percentual_votos_brancos(),
            "votos_por_candidato": [],
            "status": None,
            "eleito": None,
        }

        candidato_eleito: Optional[Candidato] = None
        status_apuracao: Optional[ResultadoApuracao] = None

        for candidato in self.candidatos:
            votos = self.get_total_votos_candidato(candidato.id_candidato)
            resultado["votos_por_candidato"].append(
                {"candidato": candidato, "votos": votos}
            )

            if self.get_total_votos_validos() == 0:
                status_apuracao = ResultadoApuracao.ANULADA
                break

            if candidato_eleito is None:
                candidato_eleito = candidato
                status_apuracao = ResultadoApuracao.CANDIDATO_ELEITO
            else:
                votos_eleito = self.get_total_votos_candidato(
                    candidato_eleito.id_candidato
                )
                if votos > votos_eleito:
                    candidato_eleito = candidato
                    status_apuracao = ResultadoApuracao.CANDIDATO_ELEITO
                elif votos == votos_eleito:
                    status_apuracao = ResultadoApuracao.EMPATE
                    candidato_eleito = None

        if (
            candidato_eleito
            and self.get_total_votos_candidato(candidato_eleito.id_candidato)
            < self.votos_brancos
        ):
            status_apuracao = ResultadoApuracao.ANULADA
            candidato_eleito = None

        resultado["status"] = status_apuracao
        resultado["eleito"] = candidato_eleito

        return resultado
