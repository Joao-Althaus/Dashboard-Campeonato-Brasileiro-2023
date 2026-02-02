class Partida:
    def __init__(
        self,
        id_partida: int,
        rodada: int,
        data: str,
        mandante: str,
        visitante: str,
        gols_mandante: int,
        gols_visitante: int,
        estadio: str
    ):
        self.id = id_partida
        self.rodada = rodada
        self.data = data
        self.mandante = mandante
        self.visitante = visitante
        self.gols_mandante = gols_mandante
        self.gols_visitante = gols_visitante
        self.estadio = estadio

    def resultado(self):
        if self.gols_mandante > self.gols_visitante:
            return "MANDANTE"
        elif self.gols_visitante > self.gols_mandante:
            return "VISITANTE"
        return "EMPATE"
