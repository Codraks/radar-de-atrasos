"""
Treina o modelo de classificação binária "atraso > 30 min" (baseline
de regressão logística e, em seguida, XGBoost) com validação temporal.

Implementação prevista para a Fase 4.
"""


def train_model(processed_dir: str, model_out: str) -> None:
    raise NotImplementedError("Implementação prevista para a Fase 4")


if __name__ == "__main__":
    train_model("data/processed", "ml/model.pkl")
