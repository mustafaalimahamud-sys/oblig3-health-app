"""
Command-line interface for the Health App.
"""

from .health import Health
from .data import load_records, save_records, get_statistics


def add_record(records):
    while True:
        try:
            name = input("Enter name: ")
            weight = float(input("Enter weight (kg): "))
            height = float(input("Enter height (m): "))

            record = Health(name, weight, height)
            records.append(record)

            save_records(records)

            ideal = record.get_ideal_weight()
            category = record.get_category()

            print(
                f"Added {name}: BMI {record.bmi} ({category}) | "
                f"Ideal: {ideal}kg | Advice: {record.get_health_advice()}"
            )

            break

        except Exception:
            print("Invalid input, please try again")


def view_records(records):
    if not records:
        print("No records found")
        return

    for r in records:
        diff = round(r.weight_kg - r.get_ideal_weight(), 1)

        print(
            f"{r.name} | BMI: {r.bmi} | Category: {r.get_category()} "
            f"| Ideal weight difference: {diff}kg"
        )


def view_statistics():
    stats = get_statistics()

    print("Total records:", stats["total_records"])
    print("Average BMI:", stats["avg_bmi"])
    print("Most common category:", stats["most_common_category"])
    print("Distribution:", stats["category_distribution"])


def main():
    records = load_records()

    while True:
        print("\nHealth App")
        print("1 Add Health Record")
        print("2 View All Records")
        print("3 View Statistics")
        print("4 Save & Quit")

        choice = input("Choose option: ")

        if choice == "1":
            add_record(records)

        elif choice == "2":
            view_records(records)

        elif choice == "3":
            view_statistics()

        elif choice == "4":
            save_records(records)
            print("Saved. Goodbye.")
            break

        else:
            print("Invalid option")


if __name__ == "__main__":
    main()
