import pandas as pd
import os

# --- CONFIGURARE (Constante) ---
INPUT_DIR = 'data_input'
OUTPUT_DIR = 'data_output'

# Numele fisierelor
DATA_FILENAME = 'Cost_of_Living_Index_by_Country_2024.csv'
CONTINENTS_FILENAME = 'continente.csv'

# Construim caile complete
DATA_PATH = INPUT_DIR + '/' + DATA_FILENAME
CONTINENTS_PATH = INPUT_DIR + '/' + CONTINENTS_FILENAME


def incarca_date():
    """
    Citeste CSV-ul cu date economice si CSV-ul cu continente.
    Combina cele doua seturi de date.
    """
    print(f"    [preluare_date] Se citesc fisierele din: {INPUT_DIR}")

    # Verificam/Cream folderul de output
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        print(f"    [preluare_date] Am creat folderul '{OUTPUT_DIR}'")

    # 1. Incarcam Datele Economice
    try:
        df = pd.read_csv(DATA_PATH)
    except FileNotFoundError:
        print(f"EROARE CRITICA: Nu gasesc '{DATA_FILENAME}' in folderul '{INPUT_DIR}'.")
        exit()

    # 2. Incarcam Maparea Continentelor
    try:
        continents_df = pd.read_csv(CONTINENTS_PATH)
        # Convertim tabelul in Dictionar: {'Romania': 'Europe', ...}
        # zip() ia coloana Country si coloana Continent si le perecheaza
        continent_map = dict(zip(continents_df['Country'], continents_df['Continent']))
        print("    [preluare_date] Fisierul de continente incarcat cu succes.")
    except FileNotFoundError:
        print(f"ATENTIE: Nu gasesc '{CONTINENTS_FILENAME}'. Tarile vor fi marcate 'Other'.")
        continent_map = {}

    # 3. Aplicam Maparea
    df['Continent'] = df['Country'].map(continent_map).fillna('Other')

    return df