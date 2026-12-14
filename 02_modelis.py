import csv
import sys
from pathlib import Path

from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split


ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "tirs.csv"
TARGET_THRESHOLD = 23.0
FEATURE_COLUMNS = (
    "cylinders",
    "displacement",
    "horsepower",
    "weight",
    "acceleration",
    "model_year",
)
TEST_SIZE = 0.2
RANDOM_STATE = 42


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")

    with DATA_FILE.open("r", encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))
    if not rows:
        raise ValueError(f"Sakartotaja datu faila nav rindu: {DATA_FILE}")

    required_columns = set(FEATURE_COLUMNS) | {"mpg"}
    if not required_columns.issubset(rows[0]):
        raise ValueError(
            "Sakartotaja datu faila trukst nepieciesamo kolonnu: "
            f"{', '.join(sorted(required_columns - set(rows[0])))}"
        )

    features = [[float(row[name]) for name in FEATURE_COLUMNS] for row in rows]
    labels = [int(float(row["mpg"]) >= TARGET_THRESHOLD) for row in rows]
    X_train, X_test, y_train, y_test = train_test_split(
        features,
        labels,
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE,
        stratify=labels,
    )

    model = RandomForestClassifier(
        n_estimators=300,
        min_samples_leaf=2,
        class_weight="balanced",
        random_state=RANDOM_STATE,
        n_jobs=-1,
    )
    model.fit(X_train, y_train)

    baseline = DummyClassifier(strategy="most_frequent")
    baseline.fit(X_train, y_train)

    model_accuracy = accuracy_score(y_test, model.predict(X_test))
    baseline_accuracy = accuracy_score(y_test, baseline.predict(X_test))
    important_features = sorted(
        zip(FEATURE_COLUMNS, model.feature_importances_),
        key=lambda item: item[1],
        reverse=True,
    )[:2]

    print(f"Merkis: mpg >= {TARGET_THRESHOLD:g} (augstaka degvielas efektivitate)")
    print(f"Trenina rindas: {len(X_train)}; testa rindas: {len(X_test)}")
    print(
        f"Precizitate — modelis: {model_accuracy:.3f} | "
        f"vairakuma klases bazes linija: {baseline_accuracy:.3f}"
    )
    if model_accuracy <= baseline_accuracy:
        print("Secinajums: modelis saja testa dalijuma neparspej bazes liniju.")
    else:
        print("Secinajums: modelis saja testa dalijuma parspej vairakuma klases bazes liniju.")
    print("Divas svarigakas kolonnas:")
    for name, importance in important_features:
        print(f"  {name}: {importance:.3f}")


if __name__ == "__main__":
    main()
