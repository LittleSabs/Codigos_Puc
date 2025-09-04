from data_processor import DataProcessor
from analysis import BusinessAnalyzer
from visualizer import Visualizer
import pandas as pd

csv_path = r"C:\Users\sabri\PycharmProjects\pythonProject22\projeto_fase2\steam_games.csv"
df = pd.read_csv(csv_path)

print("Colunas do CSV:")
print(df.columns.tolist())

print("\nPrimeiras linhas:")
print(df.head(5))

def main():
    # Carregar dados
    processor = DataProcessor("projeto_fase2/steam_games.csv")
    df = processor.get_data()

    analyzer = BusinessAnalyzer(df)
    viz = Visualizer()

    print("\n=== Análises ===")

    # Pergunta 1 - Top 10 jogos por Metacritic
    print("\nTop 10 jogos por Metacritic:")
    print(analyzer.top10_metacritic())

    # Pergunta 2 - Estatísticas para RPG
    print("\nEstatísticas para jogos RPG:")
    print(analyzer.rpg_stats())

    # Pergunta 3 - Top 5 publishers que mais lançaram jogos pagos
    publishers, stats = analyzer.top5_publishers_paid()
    print("\nTop 5 publishers com mais jogos pagos:")
    print(publishers)
    print("\nMédia e Mediana das avaliações positivas dos Top 5 publishers:")
    print(stats)

    # Pergunta 4 - Crescimento Linux 2018–2022
    print("\nJogos lançados para Linux (2018–2022):")
    print(analyzer.linux_growth())

    # Pergunta 5 - Correlação preço x popularidade (extra)
    print("\nCorrelação entre preço e popularidade (avaliações positivas):")
    print(analyzer.price_popularity_correlation())

    print("\n=== Gráficos ===")

    # Gráfico 1 - Suporte OS
    viz.os_support(df)

    # Gráfico 2 - Indie e Strategy (2010–2020)
    viz.indie_strategy_trend(df)

    # Gráfico extra - Preço x Avaliações Positivas
    viz.price_vs_ratings(df)

if __name__ == "__main__":
    main()
