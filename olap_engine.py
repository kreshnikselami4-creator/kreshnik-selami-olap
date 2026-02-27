import pandas as pd

# Load dataset
df = pd.read_csv("data/global_retail_sales.csv")

print("OLAP Assistant Ready 🚀")

while True:
    print("\nAvailable commands:")
    print("1 - Revenue by region")
    print("2 - Revenue for 2024")
    print("3 - Compare 2023 vs 2024 revenue")
    print("4 - Drill 2024 by quarter")
    print("5 - Region with Highest Revenue")
    print("6 - Region with Highest Profit")
    print("7 - Average Profit Margin by Region")
    print("8 - Exit")

    choice = input("\nSelect option: ")

    if choice == "1":
        result = df.groupby("region")["revenue"].sum()
        print("\nTotal Revenue by Region:")
        print(result)

    elif choice == "2":
        result = df[df["year"] == 2024]["revenue"].sum()
        print("\nTotal Revenue 2024:")
        print(result)

    elif choice == "3":
        rev_2023 = df[df["year"] == 2023]["revenue"].sum()
        rev_2024 = df[df["year"] == 2024]["revenue"].sum()
        print("\nComparison:")
        print("2023:", rev_2023)
        print("2024:", rev_2024)

    elif choice == "4":
        result = df[df["year"] == 2024].groupby("quarter")["revenue"].sum()
        print("\n2024 Revenue by Quarter:")
        print(result)

    elif choice == "5":
        result = df.groupby("region")["revenue"].sum()
        max_region = result.idxmax()
        max_value = result.max()
        print("\nRegion with Highest Revenue:")
        print(max_region, "->", max_value)

    elif choice == "6":
        result = df.groupby("region")["profit"].sum()
        max_region = result.idxmax()
        max_value = result.max()
        print("\nRegion with Highest Profit:")
        print(max_region, "->", max_value)

    elif choice == "7":
        result = df.groupby("region")["profit_margin"].mean()
        print("\nAverage Profit Margin by Region:")
        print(result)

    elif choice == "8":
        print("Goodbye 👋")
        break

    else:
        print("Invalid option")