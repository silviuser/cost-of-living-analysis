import pandas as pd
import preluare_date
import utils

# ==============================================================================
# MAIN SCRIPT - PROIECT ANALIZA DATELOR
# ==============================================================================

print(">>> [MAIN] Pornire analiza...")

# 1. Incarcare Date
df = preluare_date.incarca_date()
features = ['Cost of Living Index', 'Rent Index', 'Groceries Index',
            'Restaurant Price Index', 'Local Purchasing Power Index']
X = df[features]

# 2. Statistici si Corelatii
print(">>> [MAIN] Generare statistici...")
stats = utils.calculeaza_statistici(X)
stats.to_csv(preluare_date.OUTPUT_DIR + '/output_statistici_descriptive.csv')

corr_matrix = X.corr()
utils.save_heatmap(corr_matrix)

# 3. Analiza PCA
print(">>> [MAIN] Rulare PCA...")
pca_full, X_pca_scores, loadings, X_scaled = utils.ruleaza_pca(X)

loadings_df = pd.DataFrame(loadings[:, :2], columns=['PC1', 'PC2'], index=features)
loadings_df.to_csv(preluare_date.OUTPUT_DIR + '/output_pca_loadings.csv')

# Salvare CSV Varianta
pca_table = pd.DataFrame({
    'Componenta': [f'PC{i+1}' for i in range(5)],
    'Eigenvalue': pca_full.explained_variance_,
    'Varianta_%': pca_full.explained_variance_ratio_ * 100
})
pca_table.to_csv(preluare_date.OUTPUT_DIR + '/output_pca_varianta.csv', index=False)

# Generare Grafice PCA
utils.save_scree_plot(pca_full.explained_variance_)
utils.save_circle(loadings, features)

# Salvare harta scoruri (Figura 4)
df['PC1'] = X_pca_scores[:, 0]
df['PC2'] = X_pca_scores[:, 1]
utils.save_map(df, 'PC1', 'PC2', 'Continent',
               'grafic_harta_tari_pca.png',
               'Figura 4. Harta Economică pe Continente')

# 4. Analiza Clustere
print(">>> [MAIN] Rulare Clustering...")
linked_matrix, cluster_labels = utils.ruleaza_clustering(X_scaled, n_clusters=3)

# Generare Dendrograma (Figura 5)
utils.save_dendrogram(linked_matrix, df['Country'].values)

# Salvare Rezultate Finale
df['Cluster_Ierarhic'] = cluster_labels
df.to_csv(preluare_date.OUTPUT_DIR + '/output_rezultate_finale.csv', index=False)

# Generare Harta Clustere (Figura 6)
utils.save_map(df, 'PC1', 'PC2', 'Cluster_Ierarhic',
               'grafic_cluster_ierarhic_pca.png',
               'Figura 6. Distribuția Clusterelor Ierarhice')

print(f">>> [MAIN] Analiza finalizata! Rezultatele sunt in folderul '{preluare_date.OUTPUT_DIR}'.")