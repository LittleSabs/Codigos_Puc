import pandas as pd

class BusinessAnalyzer:
    def __init__(self, df: pd.DataFrame):
        self.df = df

    # Pergunta 1
    def top10_metacritic(self):
        df_sorted = self.df.sort_values(
            by=["metacritic_score", "release_date"], ascending=[False, True]
        )
        return df_sorted[["title", "metacritic_score", "release_date"]].head(10)

    # Pergunta 2
    def rpg_stats(self):
        rpg = self.df[self.df["genres"].str.contains("rpg|role-playing", na=False)]
        return {
            "avg_dlc": rpg["dlc_count"].mean(),
            "max_dlc": rpg["dlc_count"].max(),
            "avg_pos": rpg["positive_ratings"].mean(),
            "max_pos": rpg["positive_ratings"].max(),
            "avg_neg": rpg["negative_ratings"].mean(),
            "max_neg": rpg["negative_ratings"].max(),
            "avg_demo": rpg["demo_materials"].mean(),
            "max_demo": rpg["demo_materials"].max(),
        }

    # Pergunta 3
    def top5_publishers_paid(self):
        paid = self.df[self.df["price"] > 0]
        publishers = paid.groupby("publisher").size().sort_values(ascending=False).head(5)
        stats = paid.groupby("publisher")["positive_ratings"].agg(["mean", "median"])
        return publishers, stats.loc[publishers.index]

    # Pergunta 4
    def linux_growth(self):
        linux_games = self.df[self.df["platforms"].str.contains("linux", na=False)]
        return linux_games.groupby(self.df["release_date"].dt.year).size().loc[2018:2022]

    # Pergunta 5 (extra)
    def price_popularity_correlation(self):
        subset = self.df[self.df["price"] > 0]  # só jogos pagos
        correlation = subset["price"].corr(subset["positive_ratings"])
        return correlation
