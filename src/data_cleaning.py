def clean_data(df):
    df = df.copy()

    # Remove duplicates
    df = df.drop_duplicates()

    # Convert price to numeric
    df["price"] = df["price"].str.replace("$", "", regex=False)
    df["price"] = df["price"].str.replace(",", "", regex=False)
    df["price"] = df["price"].astype(float)

    # Extract mileage and convert to numeric
    df["milage"] = df["milage"].str.replace(",", "")
    df["milage"] = df["milage"].str.replace(" mi.", "")
    df["milage"] = df["milage"].astype(float)

    df = df.rename(columns={"milage": "mileage"}) # Correcting the typo in the column name

    return df

def filter_data(df):
    df = df[df["price"] <= 100000].copy()

    excluded_brands = [
        "Bentley",
        "Maserati",
        "Lamborghini",
        "Aston",
        "Ferrari",
        "Rolls-Royce",
        "McLaren",
        "Lotus",
        "Maybach",
        "Karma",
        "Bugatti"
    ]

    df = df[~df["brand"].isin(excluded_brands)].copy()

    return df


