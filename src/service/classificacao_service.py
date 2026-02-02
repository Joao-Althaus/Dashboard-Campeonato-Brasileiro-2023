from src.model.loader import load_todos_resultados
from src.model.time import Time
from src.model.partida_model import Partida
import numpy as np
import pandas as pd

def carregar_times() -> dict[str,Time]:
    resultados = load_todos_resultados()
    times = {}

    for _, linha in resultados.iterrows():
        mandante = linha["MANDANTE"]
        visitante = linha["VISITANTE"]

        if mandante not in times:
            times[mandante] = Time(mandante)

        if visitante not in times:
            times[visitante] = Time(visitante)

    return times

def carregar_partidas_rodada(rodada: int) -> list[Partida]:
    resultados = load_todos_resultados()

    partidas_ate_rodada = resultados[resultados["ROD"]==rodada]

    partidas_return = []

    for _,linha in partidas_ate_rodada.iterrows():
        partida = Partida(
            id_partida=linha["PARTIDA"],
            rodada=linha["ROD"],
            data=linha["DATA"],
            mandante=linha["MANDANTE"],
            visitante=linha["VISITANTE"],
            gols_mandante=linha["PLACAR_MANDANTE"],
            gols_visitante=linha["PLACAR_VISITANTE"],
            estadio=linha["ESTADIO"]
                          )
        partidas_return.append(partida)

    return partidas_return


def carregar_classificacao(rodada:int) -> list[Time]:
    times = carregar_times()

    for r in range(1,rodada+1):              
        partidas = carregar_partidas_rodada(r)
        for p in partidas:
            times[p.mandante].registrar_partida(
                p.gols_mandante, p.gols_visitante
            )
            times[p.visitante].registrar_partida(
                p.gols_visitante, p.gols_mandante
            )

    return sorted(
        times.values(),
        key=lambda t: (t.pontos, t.vitorias, t.saldo, t.gols_pro),
        reverse=True)


