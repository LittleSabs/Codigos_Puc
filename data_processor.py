import pandas as pd

class DataProcessor:
    def __init__(self, csv_path: str):
        self.df = pd.read_csv(csv_path)
        self._clean_data()

    def _clean_data(self):
        # Converter Release date em datetime
        if "Release date" in self.df.columns:
            self.df["Release date"] = pd.to_datetime(
                self.df["Release date"], errors="coerce"
            )
        else:
            self.df["Release date"] = pd.NaT

        # Converter colunas numéricas
        numeric_cols = [
            "Price", "DLC count", "Metacritic score",
            "Positive", "Negative"
        ]
        for col in numeric_cols:
            if col in self.df.columns:
                self.df[col] = pd.to_numeric(self.df[col], errors="coerce").fillna(0)
            else:
                self.df[col] = 0

        # Garantir que OS sejam booleanos
        for col in ["Windows", "Mac", "Linux"]:
            if col in self.df.columns:
                self.df[col] = self.df[col].astype(bool)
            else:
                self.df[col] = False

        # Preencher valores nulos em texto
        text_cols = ["Name", "Publishers", "Genres"]
        for col in text_cols:
            if col in self.df.columns:
                self.df[col] = self.df[col].fillna("Unknown")
            else:
                self.df[col] = "Unknown"

    def get_data(self):
        return self.df
