import pandas as pd

class DataProcessor:
    def __init__(self, csv_path: str):
        self.df = pd.read_csv(csv_path)
        self._clean_data()

    def _clean_data(self):
        # Garantir que release_date é datetime
        if "release_date" in self.df.columns:
            self.df["release_date"] = pd.to_datetime(
                self.df["release_date"], errors="coerce"
            )
        else:
            self.df["release_date"] = pd.NaT

        # Converter colunas numéricas
        numeric_cols = [
            "positive_ratings", "negative_ratings", "dlc_count",
            "screenshots", "movies", "metacritic_score", "price"
        ]
        for col in numeric_cols:
            if col in self.df.columns:
                self.df[col] = pd.to_numeric(self.df[col], errors="coerce").fillna(0)
            else:
                self.df[col] = 0  # cria se não existir

        # Criar materiais de demonstração (screenshots + movies)
        if "screenshots" in self.df.columns and "movies" in self.df.columns:
            self.df["demo_materials"] = self.df["screenshots"] + self.df["movies"]
        else:
            self.df["demo_materials"] = 0

        # Normalizar publisher e gêneros
        if "publisher" in self.df.columns:
            self.df["publisher"] = self.df["publisher"].fillna("Unknown")
        else:
            self.df["publisher"] = "Unknown"

        if "genres" in self.df.columns:
            self.df["genres"] = self.df["genres"].fillna("").str.lower()
        else:
            self.df["genres"] = ""

        # Normalizar título
        if "title" in self.df.columns:
            self.df["title"] = self.df["title"].fillna("Unknown")
        else:
            self.df["title"] = "Unknown"

    def get_data(self):
        return self.df
