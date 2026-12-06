from pathlib import Path

import pandas as pd
from sklearn.neighbors import KNeighborsClassifier


DATA_PATH = Path(__file__).with_name("products.csv")
FEATURE_COLUMNS = ["feature1", "feature2", "feature3"]
REQUIRED_COLUMNS = ["product", *FEATURE_COLUMNS, "label"]


class RecommendationSystem:
    """Recomienda productos parecidos usando sus características numéricas."""

    def __init__(self, csv_path: Path = DATA_PATH) -> None:
        self.products = pd.read_csv(csv_path)
        missing_columns = set(REQUIRED_COLUMNS) - set(self.products.columns)
        if missing_columns:
            missing = ", ".join(sorted(missing_columns))
            raise ValueError(f"Faltan columnas requeridas en el CSV: {missing}")
        if len(self.products) < 2:
            raise ValueError("El CSV debe contener al menos dos productos.")
        if self.products[REQUIRED_COLUMNS].isna().any().any():
            raise ValueError("El CSV contiene valores vacíos en las columnas requeridas.")
        if self.products["product"].duplicated().any():
            raise ValueError("Cada producto debe tener un nombre único.")

        self.products = self.products.reset_index(drop=True)
        self.model = KNeighborsClassifier(n_neighbors=min(3, len(self.products)))
        self.model.fit(self.products[FEATURE_COLUMNS], self.products["label"])

    def recommend(self, product_name: str, n_recommendations: int = 3) -> pd.DataFrame:
        """Devuelve hasta N productos cercanos, excluyendo el producto de consulta."""
        if n_recommendations < 1:
            raise ValueError("n_recommendations debe ser al menos 1.")

        matches = self.products.index[self.products["product"] == product_name]
        if matches.empty:
            raise ValueError(f"No se encontró el producto: {product_name}")

        product_index = int(matches[0])
        product = self.products.iloc[[product_index]]
        predicted_label = self.model.predict(product[FEATURE_COLUMNS])[0]
        distances, indices = self.model.kneighbors(
            product[FEATURE_COLUMNS],
            n_neighbors=len(self.products),
        )

        candidates = []
        other_candidates = []
        for distance, candidate_index in zip(distances[0], indices[0]):
            if candidate_index == product_index:
                continue

            candidate = self.products.iloc[int(candidate_index)]
            recommendation = {
                "product": candidate["product"],
                "label": candidate["label"],
                "distance": float(distance),
            }
            other_candidates.append(recommendation)
            if candidate["label"] == predicted_label:
                candidates.append(recommendation)

        if not candidates:
            candidates = other_candidates

        return pd.DataFrame(candidates[:n_recommendations])


def recommend(
    product_name: str,
    n_recommendations: int = 3,
    csv_path: Path = DATA_PATH,
) -> pd.DataFrame:
    """Recomienda productos desde el CSV indicado."""
    recommender = RecommendationSystem(csv_path)
    return recommender.recommend(product_name, n_recommendations)


def main() -> None:
    product_name = "Laptop"
    recommendations = recommend(product_name)

    print(f"Productos recomendados para {product_name}:")
    if recommendations.empty:
        print("No se encontraron productos similares.")
        return

    print(recommendations.to_string(index=False))


if __name__ == "__main__":
    main()
