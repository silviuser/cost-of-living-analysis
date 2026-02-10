# 📊 Analiza Costului Vieții pe Țări — Proiect DSAD

Proiect de **Analiza Datelor** care studiază costul vieții la nivel global (122 de țări) folosind tehnici de **Analiză în Componente Principale (PCA)** și **Clustering Ierarhic**, pe baza datelor din 2024.

---

## 🎯 Obiectiv

Identificarea **tiparelor economice** între țări prin reducerea dimensionalității datelor și gruparea țărilor cu profile economice similare, cu accent pe poziționarea **României** în context global.

---

## 📁 Structura Proiectului

```
DSAD_proiect/
├── main.py                 # Script principal — orchestrează întreaga analiză
├── preluare_date.py        # Modul de încărcare și pregătire a datelor
├── utils.py                # Funcții utilitare (statistici, PCA, clustering, grafice)
├── data_input/
│   ├── Cost_of_Living_Index_by_Country_2024.csv   # Dataset principal (Numbeo 2024)
│   └── continente.csv                              # Mapare țări → continente
├── data_output/            # Rezultate generate automat
│   ├── output_statistici_descriptive.csv
│   ├── output_pca_loadings.csv
│   ├── output_pca_varianta.csv
│   ├── output_rezultate_finale.csv
│   ├── grafic_matrice_corelatie.png
│   ├── grafic_scree_plot.png
│   ├── grafic_cerc_corelatii.png
│   ├── grafic_harta_tari_pca.png
│   ├── grafic_dendrograma.png
│   └── grafic_cluster_ierarhic_pca.png
└── README.md
```

---

## 📌 Variabile Analizate

| Variabilă | Descriere |
|---|---|
| **Cost of Living Index** | Indicele costului vieții (fără chirie) |
| **Rent Index** | Indicele chiriilor |
| **Groceries Index** | Indicele prețurilor alimentelor |
| **Restaurant Price Index** | Indicele prețurilor în restaurante |
| **Local Purchasing Power Index** | Indicele puterii locale de cumpărare |

> Sursa datelor: [Numbeo — Cost of Living Index by Country 2024](https://www.numbeo.com/cost-of-living/rankings_by_country.jsp)

---

## ⚙️ Metodologie

### 1. Prelucrarea Datelor
- Încărcarea dataset-ului economic și a mapării pe continente
- Combinarea celor două surse într-un singur DataFrame

### 2. Statistici Descriptive și Corelații
- Calcul medie, deviație standard, skewness, kurtosis
- Generare **matrice de corelație** (heatmap)

### 3. Analiza în Componente Principale (PCA)
- Standardizarea datelor cu `StandardScaler`
- Extragerea componentelor principale (5 componente)
- Generare **Scree Plot** și **Cercul Corelațiilor**
- Proiecția țărilor pe primele 2 componente (**harta economică**)

### 4. Clustering Ierarhic
- Metoda **Ward** cu distanță euclidiană
- Generare **dendrogramă** și vizualizarea clusterelor pe harta PCA
- Împărțirea țărilor în **3 clustere** economice

---

## 📊 Exemple de Grafice Generate

| Grafic | Descriere |
|---|---|
| Matricea de Corelație | Relațiile dintre variabilele economice |
| Scree Plot | Varianța explicată de fiecare componentă principală |
| Cercul Corelațiilor | Saturațiile variabilelor pe PC1 și PC2 |
| Harta Economică PCA | Distribuția țărilor pe continente în spațiul PCA |
| Dendrograma | Structura ierarhică a clusterelor |
| Harta Clusterelor | Distribuția clusterelor ierarhice pe componente PCA |

---

## 🚀 Cum Rulezi Proiectul

### Cerințe Preliminare

- **Python 3.8+**
- Biblioteci necesare:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn scipy
```

### Rulare

```bash
python main.py
```

Rezultatele (CSV-uri + grafice PNG) vor fi generate automat în folderul `data_output/`.

---

## 🛠️ Tehnologii Utilizate

- **Python 3** — limbaj de programare
- **Pandas** — manipulare și analiză de date
- **NumPy** — calcule numerice
- **Matplotlib & Seaborn** — vizualizări grafice
- **Scikit-learn** — PCA și clustering ierarhic
- **SciPy** — dendrogramă (linkage ierarhic)

---

## 👤 Autor

Proiect realizat pentru disciplina **DSAD** (Data Science / Analiza Datelor).
