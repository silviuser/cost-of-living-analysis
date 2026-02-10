import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.cluster import AgglomerativeClustering
from scipy.cluster.hierarchy import dendrogram, linkage
import preluare_date  # Importam constantele (OUTPUT_DIR)


# ==============================================================================
# PARTEA A: ANALITICA (Calcule)
# ==============================================================================

def calculeaza_statistici(X):
    """Calculeaza statistici descriptive."""
    desc = X.describe().T
    desc['skewness'] = X.skew()
    desc['kurtosis'] = X.kurt()
    return desc


def ruleaza_pca(X):
    """Face standardizarea si PCA."""
    # 1. Standardizare
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # 2. PCA complet (5 componente)
    pca_full = PCA(n_components=5)
    pca_full.fit(X_scaled)

    # 3. PCA redus (2 componente pentru grafice)
    pca_2 = PCA(n_components=2)
    X_pca_scores = pca_2.fit_transform(X_scaled)

    # 4. Loadings (Saturatii)
    loadings = pca_full.components_.T * np.sqrt(pca_full.explained_variance_)

    return pca_full, X_pca_scores, loadings, X_scaled


def ruleaza_clustering(X_scaled, n_clusters=3):
    """Face clustering ierarhic."""
    # Matricea linkage pentru dendrograma
    linked = linkage(X_scaled, method='ward')

    # Modelul pentru etichete
    model = AgglomerativeClustering(n_clusters=n_clusters, metric='euclidean', linkage='ward')
    labels = model.fit_predict(X_scaled)

    return linked, labels


# ==============================================================================
# PARTEA B: PLOTTING (Grafice)
# ==============================================================================

def save_heatmap(corr_matrix):
    plt.figure(figsize=(10, 8))
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f")
    plt.title('Figura 1. Matricea de Corelație')
    plt.tight_layout()
    plt.savefig(preluare_date.OUTPUT_DIR + '/grafic_matrice_corelatie.png')
    plt.close()


def save_scree_plot(eigenvalues):
    plt.figure(figsize=(10, 6))
    plt.plot(range(1, 6), eigenvalues, marker='o', linestyle='-', color='b')
    plt.axhline(y=1, color='r', linestyle='--', label='Kaiser (Val=1)')
    plt.title('Figura 2. Scree Plot')
    plt.grid(True)
    plt.legend()
    plt.savefig(preluare_date.OUTPUT_DIR + '/grafic_scree_plot.png')
    plt.close()


def save_circle(loadings, feature_names):
    plt.figure(figsize=(8, 8))
    plt.xlim(-1.1, 1.1)
    plt.ylim(-1.1, 1.1)
    for i in range(len(feature_names)):
        plt.arrow(0, 0, loadings[i, 0], loadings[i, 1], head_width=0.03, color='red')
        plt.text(loadings[i, 0] * 1.15, loadings[i, 1] * 1.15, feature_names[i], color='black')

    circle = plt.Circle((0, 0), 1, color='blue', fill=False, linestyle='--')
    plt.gca().add_artist(circle)
    plt.grid(True)
    plt.title('Figura 3. Cercul Corelațiilor')
    plt.savefig(preluare_date.OUTPUT_DIR + '/grafic_cerc_corelatii.png')
    plt.close()


def save_map(df, x_col, y_col, hue_col, filename, title):
    plt.figure(figsize=(14, 10))
    sns.scatterplot(x=x_col, y=y_col, hue=hue_col, data=df,
                    s=100, palette='viridis' if hue_col == 'Continent' else 'bright')

    # Etichetare
    for i in range(df.shape[0]):
        if df['Country'][i] == 'Romania':
            plt.text(df[x_col][i] + 0.1, df[y_col][i], 'ROMANIA', fontsize=12, fontweight='bold', color='red')
        elif abs(df[x_col][i]) > 3.5 or abs(df[y_col][i]) > 3:
            plt.text(df[x_col][i], df[y_col][i], df['Country'][i], fontsize=8)

    plt.title(title)
    plt.xlabel('PC1 - Costuri')
    plt.ylabel('PC2 - Putere de Cumpărare')
    plt.grid(True, alpha=0.3)
    if hue_col == 'Continent':
        plt.legend(bbox_to_anchor=(1.01, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig(preluare_date.OUTPUT_DIR + '/' + filename)
    plt.close()


def save_dendrogram(linked, labels):
    plt.figure(figsize=(15, 8))
    dendrogram(linked, orientation='top', labels=labels,
               distance_sort='descending', show_leaf_counts=True)
    plt.title('Figura 5. Dendrograma (Clustering Ierarhic)')
    plt.xlabel('Țări')
    plt.ylabel('Distanța Euclidiană')
    plt.xticks(rotation=90, fontsize=8)
    plt.tight_layout()
    plt.savefig(preluare_date.OUTPUT_DIR + '/grafic_dendrograma.png')
    plt.close()