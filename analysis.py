import pandas as pd

class BusinessAnalyzer:
    def __init__(self, df: pd.DataFrame):
        self.df = df

    # Pergunta 1
    def top10_metacritic(self):
        df_sorted = self.df.sort_values(
            by=["Metacritic score", "Release date"], ascending=[False, True]
        )
        return df_sorted[["Name", "Metacritic score", "Release date"]].head(10)

    # Pergunta 2
    def rpg_stats(self):
        rpg = self.df[self.df["Genres"].str.contains("rpg|role-playing", na=False, case=False)]
        return {
            "avg_dlc": rpg["DLC count"].mean(),
            "max_dlc": rpg["DLC count"].max(),
            "avg_pos": rpg["Positive"].mean(),
            "max_pos": rpg["Positive"].max(),
            "avg_neg": rpg["Negative"].mean(),
            "max_neg": rpg["Negative"].max(),
        }

    # Pergunta 3
    def top5_publishers_paid(self):
        paid = self.df[self.df["Price"] > 0]
        publishers = paid.groupby("Publishers").size().sort_values(ascending=False).head(5)
        stats = paid.groupby("Publishers")["Positive"].agg(["mean", "median"])
        return publishers, stats.loc[publishers.index]

    # Pergunta 4
    def linux_growth(self):
        # agora usamos a coluna booleana "Linux"
        linux_games = self.df[self.df["Linux"] == True]
        return linux_games.groupby(self.df["Release date"].dt.year).size().loc[2018:2022]

    # Pergunta 5 (extra)
    def price_popularity_correlation(self):
        subset = self.df[self.df["Price"] > 0]  # só jogos pagos
        correlation = subset["Price"].corr(subset["Positive"])
        return correlation

