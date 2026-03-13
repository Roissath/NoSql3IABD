from pathlib import Path
import re
import unicodedata

import pandas as pd


DATA_DIR = Path(__file__).resolve().parent.parent / "data"
CLEAN_DIR = Path(__file__).resolve().parent.parent / "clean"
TARGET_DEPARTMENT = "35"


def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    def _norm(name: str) -> str:
        text = unicodedata.normalize("NFKD", str(name)).encode("ascii", "ignore").decode("ascii")
        text = text.lower().strip()
        text = re.sub(r"[^a-z0-9]+", "_", text)
        text = re.sub(r"_+", "_", text).strip("_")
        return text

    df = df.copy()
    df.columns = [_norm(c) for c in df.columns]
    return df


def norm_department(value: str) -> str:
    v = str(value).strip().upper()
    if v in {"2A", "2B"}:
        return v
    digits = re.sub(r"\D", "", v)
    if digits == "":
        return ""
    return digits.zfill(2)


def norm_insee_commune(value: str) -> str:
    v = str(value).strip().upper()
    v = re.sub(r"\s+", "", v)
    if re.fullmatch(r"\d+", v):
        return v.zfill(5)
    return v


def read_candidates(path: Path) -> pd.DataFrame:
    try:
        return pd.read_csv(
            path,
            sep=";",
            dtype=str,
            encoding="utf-8",
            engine="python",
            on_bad_lines="skip",
        )
    except UnicodeDecodeError:
        return pd.read_csv(
            path,
            sep=";",
            dtype=str,
            encoding="latin-1",
            engine="python",
            on_bad_lines="skip",
        )


def read_csv_auto(path: Path) -> pd.DataFrame:
    return pd.read_csv(path, sep=None, engine="python", dtype=str)


def filter_heads_of_list(df: pd.DataFrame) -> pd.DataFrame:
    if "tete_de_liste" in df.columns:
        yes_values = {"1", "O", "OUI", "TRUE", "T", "Y", "YES", "X"}
        mask = df["tete_de_liste"].fillna("").str.strip().str.upper().isin(yes_values)
        filtered = df[mask]
        if len(filtered) > 0:
            return filtered

    if "ordre" in df.columns:
        return df[df["ordre"].fillna("").str.strip() == "1"]

    return df


def main() -> None:
    candidats_file = DATA_DIR / "candidats-2026.csv"
    communes_file = DATA_DIR / "communes.csv"
    insee_file = DATA_DIR / "insee_communes.csv"

    for file_path in [candidats_file, communes_file, insee_file]:
        if not file_path.exists():
            raise FileNotFoundError(f"Fichier manquant: {file_path}")

    CLEAN_DIR.mkdir(parents=True, exist_ok=True)

    candidats = normalize_columns(read_candidates(candidats_file))
    communes = normalize_columns(read_csv_auto(communes_file))
    insee = normalize_columns(read_csv_auto(insee_file))

    if "code_departement" in candidats.columns:
        candidats["code_departement"] = candidats["code_departement"].map(norm_department)
    if "code_commune" in candidats.columns:
        candidats["code_commune_insee"] = candidats["code_commune"].map(norm_insee_commune)

    if "code_departement" in communes.columns:
        communes["code_departement"] = communes["code_departement"].map(norm_department)
    if "code_commune_insee" in communes.columns:
        communes["code_commune_insee"] = communes["code_commune_insee"].map(norm_insee_commune)

    if "codgeo" in insee.columns:
        insee["code_commune_insee"] = insee["codgeo"].map(norm_insee_commune)
    elif "code_commune_insee" in insee.columns:
        insee["code_commune_insee"] = insee["code_commune_insee"].map(norm_insee_commune)
    else:
        raise ValueError("Le fichier INSEE ne contient ni 'CODGEO' ni 'code_commune_insee'.")

    candidats_35 = candidats[candidats["code_departement"] == TARGET_DEPARTMENT].copy()
    candidats_35 = filter_heads_of_list(candidats_35)

    communes_35 = communes[communes["code_departement"] == TARGET_DEPARTMENT].copy()

    insee_35 = insee[insee["code_commune_insee"].str.startswith(TARGET_DEPARTMENT, na=False)].copy()

    candidats_35.to_csv(CLEAN_DIR / "candidats-2026-35.csv", index=False)
    communes_35.to_csv(CLEAN_DIR / "communes-35.csv", index=False)
    insee_35.to_csv(CLEAN_DIR / "insee_communes-35.csv", index=False)

    print("ETL terminé pour le département 35")
    print(f"- candidats: {len(candidats_35)} lignes")
    print(f"- communes: {len(communes_35)} lignes")
    print(f"- insee: {len(insee_35)} lignes")
    print(f"Dossier de sortie: {CLEAN_DIR}")


if __name__ == "__main__":
    main()
