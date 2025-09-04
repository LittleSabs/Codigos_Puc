import matplotlib.pyplot as plt

class Visualizer:
    def __init__(self):
        plt.style.use("seaborn-muted")

    # Gráfico 1 - Suporte a Sistemas Operacionais
    def os_support(self, df):
        os_counts = {"windows": 0, "mac": 0, "linux": 0}
        for os_name in os_counts.keys():
            if "platforms" in df.columns:
                os_counts[os_name] = df["platforms"].str.contains(os_name, na=False).sum()

        plt.figure(figsize=(6, 6))
        plt.pie(os_counts.values(), labels=os_counts.keys(), autopct="%.1f%%")
        plt.title("Percentual de jogos por sistema operacional")
        plt.show()

    # Gráfico 2 - Indie e Strategy (2010–2020)
    def indie_strategy_trend(self, df):
        if "genres" not in df.columns or "release_date" not in df.columns:
            print("⚠️ Dados insuficientes para gerar gráfico Indie/Strategy")
            return

        subset = df[
            (df["genres"].str.contains("indie|strategy", na=False))
            & (df["release_date"].dt.year.between(2010, 2020))
        ]

        trend = subset.groupby([df["release_date"].dt.year, "genres"]).size().unstack(fill_value=0)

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
        if "price" not in df.columns or "positive_ratings" not in df.columns:
            print("⚠️ Dados insuficientes para gerar gráfico Preço x Avaliações Positivas")
            return

        plt.figure(figsize=(7, 5))
        plt.scatter(df["price"], df["positive_ratings"], alpha=0.5)
        plt.title("Preço x Avaliações Positivas")
        plt.xlabel("Preço")
        plt.ylabel("Avaliações Positivas")
        plt.show()
