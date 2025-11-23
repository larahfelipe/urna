from dataclasses import dataclass
from enum import Enum, auto


class TipoVoto(Enum):
    CANDIDATO = auto()
    NULO = auto()
    BRANCO = auto()


class ResultadoApuracao(Enum):
    CANDIDATO_ELEITO = "CANDIDATO_ELEITO"
    EMPATE = "EMPATE"
    ANULADA = "ANULADA"


@dataclass
class Candidato:
    id_candidato: int
    nome_candidato: str
    nome_partido: str

    def __str__(self):
        return f"{self.id_candidato} - {self.nome_candidato} ({self.nome_partido})"
