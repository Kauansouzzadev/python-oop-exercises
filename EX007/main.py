from rich.markdown import TableBodyElement

from shipping_system import *
from rich import print
from rich.table import Table

def main():
    distancia = 10
    Viagem = [Moto(distancia), Caminhao(distancia), Drone(distancia)]

    """entrega = Drone(distancia)
    print(f"Frete de {type(entrega).__name__} em {distancia}km R${entrega.calcular_frete()}")"""

    tabela = Table(title="Tabela de fretes")
    tabela.add_column("Distancia")
    tabela.add_column("Tipo")
    tabela.add_column("Frete")


    for item in Viagem:
        tabela.add_row(f"{distancia}",f"{type(item).__name__}",f"{item.calcular_frete()}")

    print(tabela)

if __name__ == "__main__":
    main()
