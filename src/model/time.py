class Time:
    def __init__(self, nome: str):
        self.nome = nome
        self.jogos = 0
        self.pontos = 0
        self.vitorias = 0
        self.empates = 0
        self.derrotas = 0
        self.gols_pro = 0
        self.gols_contra = 0

    @property
    def saldo(self):
        return self.gols_pro - self.gols_contra

    def registrar_partida(self, gols_feitos: int, gols_sofridos: int):
        self.gols_pro += gols_feitos
        self.gols_contra += gols_sofridos

        if gols_feitos > gols_sofridos:
            self.pontos += 3
            self.vitorias += 1
        elif gols_feitos == gols_sofridos:
            self.pontos += 1
            self.empates += 1
        else:
            self.derrotas += 1
