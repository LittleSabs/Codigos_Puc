import numpy as np
import pandas as pd
import os
import json
from datetime import datetime

def print_section(title: str):
    print(f"\n{'='*20} {title.upper()} {'='*20}")

def format_percentage(value, total):
    if total == 0 or pd.isna(value) or pd.isna(total):
        return "0.0%"
    return f"{(value/total)*100:.1f}%"

def safe_divide(numerator, denominator, default=0):
    if denominator == 0 or pd.isna(denominator):
        return default
    return numerator/denominator

def export_json(results, filename=None):
    if filename is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"outputs/results_{timestamp}.json"
    os.makedirs(os.path.dirname(filename), exist_ok=True)

    def convert(obj):
        if isinstance(obj, pd.DataFrame):
            return obj.to_dict('records')
        elif isinstance(obj, pd.Series):
            return obj.to_dict()
        elif isinstance(obj, np.integer):
            return int(obj)
        elif isinstance(obj, np.floating):
            return float(obj)
        elif isinstance(obj, np.ndarray):
            return obj.tolist()
        return obj

    with open(filename, 'w', encoding='utf-8') as f:
        json.dump({k: convert(v) for k,v in results.items()}, f, indent=2, ensure_ascii=False)
    print(f" Resultados exportados para {filename}")
    return filename