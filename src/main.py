from .service.classificacao_service import carregar_partidas_rodada
from .service.classificacao_service import carregar_classificacao

partidas = carregar_partidas_rodada(2)

classificacao = carregar_classificacao(2)

for t in classificacao:
    print(f"{t.nome} \t\t |  {t.jogos} \t | {t.vitorias} \t | {t.derrotas} \t | {t.empates} \t | {t.gols_pro} \t  |{t.gols_contra} \t | {t.pontos}")
    
print("\n"+"=" *80)
print(" " * 20 +" Partidas 2 Rodada Campeonato Brasiliero 2023!! " + " " * 20)
print("=" *80)

for p in partidas:
    print(f"| {p.mandante} {p.gols_mandante} x {p.gols_visitante}  {p.visitante} |\n| Estadio: {p.estadio}  {p.data}|")