from pathlib import Path
from urllib.request import urlretrieve
import pandas as pd


DATA_DIR = Path(__file__).resolve().parent.parent / "data"

URLS = {
    "candidats-2026.csv": "https://www.data.gouv.fr/api/1/datasets/r/b929c2a4-18ec-4e8b-bc37-2ff346a867cd",
    "regions-france.csv": "https://www.data.gouv.fr/api/1/datasets/r/b6ea49c0-1e1b-4381-b92c-28c44088bf29",
    "departements-france.csv": "https://www.data.gouv.fr/api/1/datasets/r/de7d0863-13e8-4010-9c75-487269f5d7ac",
    "communes.csv": "https://www.data.gouv.fr/api/1/datasets/r/dbe8a621-a9c4-4bc3-9cae-be1699c5ff25",
    "insee_raw.xls": "https://www.data.gouv.fr/api/1/datasets/r/05cc86c4-b499-40c9-84cc-fd24d92d4a45",
}


def download_file(url: str, target: Path) -> None:
    print(f"Téléchargement: {target.name}")
    urlretrieve(url, target)


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    for filename, url in URLS.items():
        download_file(url, DATA_DIR / filename)

    insee_xls = DATA_DIR / "insee_raw.xls"
    insee_csv = DATA_DIR / "insee_communes.csv"

    print("Conversion INSEE .xls -> .csv")
    df = pd.read_excel(insee_xls, engine="xlrd")
    df.to_csv(insee_csv, index=False)
    insee_xls.unlink(missing_ok=True)
    print("Fichier intermédiaire supprimé: insee_raw.xls")

    print("Terminé ✅")
    print("Fichiers prêts dans:", DATA_DIR)


if __name__ == "__main__":
    main()
