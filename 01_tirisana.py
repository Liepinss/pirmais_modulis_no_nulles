import csv
import statistics
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
RAW_FILE = ROOT / "dati" / "auto-mpg.csv"
OUTPUT_FILE = ROOT / "tirs.csv"
NUMERIC_COLUMNS = (
    "mpg",
    "cylinders",
    "displacement",
    "horsepower",
    "weight",
    "acceleration",
    "model_year",
)


def main() -> None:
    # UTF-8 izvade lauj Windows konsole attelot parskata tekstu.
    sys.stdout.reconfigure(encoding="utf-8")

    # CSV faila ir komatu atdalitaji un galvene, tapec izmanto standarta lasitaju.
    with RAW_FILE.open("r", encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        if reader.fieldnames is None:
            raise ValueError(f"Neapstradatajam failam nav galvenes: {RAW_FILE}")
        header = reader.fieldnames
        raw_rows = list(reader)

    required_columns = set(NUMERIC_COLUMNS) | {"origin", "name"}
    if not required_columns.issubset(header):
        raise ValueError(
            "Neapstradatajam failam trukst nepieciesamo kolonnu: "
            f"{', '.join(sorted(required_columns - set(header)))}"
        )

    initial_count = len(raw_rows)
    dropped = {
        "tuksas rindas": 0,
        "nepareizs lauku skaits": 0,
        "dublikati": 0,
        "trukst mpg merkvertibas": 0,
    }

    # Tuksas rindas tiek izmestas, jo tajas nav automasinu merijumu.
    nonempty_rows = []
    for row in raw_rows:
        if not any((value or "").strip() for value in row.values()):
            dropped["tuksas rindas"] += 1
        else:
            nonempty_rows.append(row)

    # Rindas ar nepareizu lauku skaitu tiek izmestas, jo vertibas nevar drosi piesaistit kolonnam.
    correctly_sized_rows = []
    for row in nonempty_rows:
        if None in row or any(value is None for value in row.values()):
            dropped["nepareizs lauku skaits"] += 1
        else:
            correctly_sized_rows.append(row)

    # Atkartotas pilnas rindas tiek izmestas, lai dublikati neietekmetu rezultatu.
    unique_rows = []
    seen_rows = set()
    for row in correctly_sized_rows:
        row_key = tuple(row[name] for name in header)
        if row_key in seen_rows:
            dropped["dublikati"] += 1
        else:
            seen_rows.add(row_key)
            unique_rows.append(row)

    # Rindas bez mpg tiek izmestas, jo tajas nav zinama prognozejama merkvertiba.
    target_rows = []
    for row in unique_rows:
        if not row["mpg"].strip():
            dropped["trukst mpg merkvertibas"] += 1
        else:
            target_rows.append(row)

    # Tuksa horsepower vertibas tiek saglabatas, jo saja datu kopa trukst tikai sezu pazimju vertibu.
    numeric_values = {name: [] for name in NUMERIC_COLUMNS}
    for row_number, row in enumerate(target_rows, start=2):
        for name in NUMERIC_COLUMNS:
            value = row[name].strip()
            if not value:
                continue
            try:
                numeric_values[name].append(float(value))
            except ValueError as error:
                raise ValueError(
                    f"Nederigs skaitlis {value!r} kolonna {name}, CSV rinda {row_number}."
                ) from error

    # Trukstosas horsepower vertibas aizpilda ar medianu, lai nezaudetu derigas automasinu rindas.
    imputed_counts = {}
    for name in NUMERIC_COLUMNS:
        if not numeric_values[name]:
            raise ValueError(f"Kolonna {name} nav vertibu, ko sakartot.")
        median = statistics.median(numeric_values[name])
        imputed_counts[name] = 0
        for row in target_rows:
            if not row[name].strip():
                row[name] = format(median, ".15g")
                imputed_counts[name] += 1
            else:
                row[name] = format(float(row[name]), ".15g")

    # Sakartotas rindas saglaba jauna faila, lai nemainitu lejupieladeto avota failu.
    with OUTPUT_FILE.open("w", encoding="utf-8", newline="") as destination:
        writer = csv.DictWriter(destination, fieldnames=header)
        writer.writeheader()
        writer.writerows(target_rows)

    final_count = len(target_rows)
    print(f"Rindas sakuma: {initial_count}")
    print("Izmestajas rindas pec iemesla:")
    for reason, count in dropped.items():
        print(f"  {reason}: {count}")
    print(f"Rindas beigas: {final_count}")
    print(f"Izmestas rindas kopa: {initial_count - final_count}")
    print(f"Aizpilditas skaitliskas vertibas: {imputed_counts}")
    print(f"Sakartotie dati saglabati seit: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
