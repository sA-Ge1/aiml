from sklearn.datasets import load_iris
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import adjusted_rand_score
import matplotlib.pyplot as plt

# Load dataset
iris = load_iris()
X = iris.data
y = iris.target  # used only for evaluation

# Feature scaling (important)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Apply K-Means
k = 3
kmeans = KMeans(n_clusters=k, random_state=42)
clusters = kmeans.fit_predict(X_scaled)

# Evaluation (optional)
print("Adjusted Rand Index:", adjusted_rand_score(y, clusters))

# Visualization using first two features
plt.scatter(X_scaled[:, 0], X_scaled[:, 1], c=clusters)
plt.scatter(
    kmeans.cluster_centers_[:, 0],
    kmeans.cluster_centers_[:, 1],
    s=200,
    marker="X"
)
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.title("K-Means Clustering (Iris Dataset)")
plt.show()
