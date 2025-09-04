import matplotlib.pyplot as plt

class Visualizer:
    def __init__(self):
        # corrigindo estilo
        plt.style.use("seaborn-v0_8-muted")

    # Gráfico 1 - Suporte a Sistemas Operacionais
    def os_support(self, df):
        os_counts = {
            "Windows": df["Windows"].sum(),
            "Mac": df["Mac"].sum(),
            "Linux": df["Linux"].sum(),
        }

        plt.figure(figsize=(6, 6))
        plt.pie(os_counts.values(), labels=os_counts.keys(), autopct="%.1f%%")
        plt.title("Percentual de jogos por sistema operacional")
        plt.show()

    # Gráfico 2 - Indie e Strategy (2010–2020)
    def indie_strategy_trend(self, df):
        subset = df[
            (df["Genres"].str.contains("indie|strategy", na=False, case=False))
            & (df["Release date"].dt.year.between(2010, 2020))
        ]

        trend = subset.groupby([df["Release date"].dt.year, "Genres"]).size().unstack(fill_value=0)

        if trend.empty:
            print("⚠️ Nenhum dado encontrado para Indie/Strategy no período 2010–2020")
            return

        trend.plot(kind="line", marker="o", figsize=(8, 5))
        plt.title("Jogos Indie e Strategy lançados (2010–2020)")
        plt.ylabel("Quantidade")
        plt.xlabel("Ano")
        plt.show()

    # Gráfico extra - Preço x Avaliações Positivas
    def price_vs_ratings(self, df):
        plt.figure(figsize=(7, 5))
        plt.scatter(df["Price"], df["Positive"], alpha=0.5)
        plt.title("Preço x Avaliações Positivas")
        plt.xlabel("Preço")
        plt.ylabel("Avaliações Positivas")
        plt.show()

