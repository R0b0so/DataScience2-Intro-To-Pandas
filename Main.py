import pandas
fishes = {
    "Fish": ["Red Snapper", "Herring", "Sea Bass"],
    "Amount Caught": [4,13,4],
    "Amount Failed": [2,21,6],
    "Price": ["high", "low", "high"]
}
labels = ["Fish a","Fish b"," Fish c","Fish d","Fish e",]

df = pandas.DataFrame(fishes,index=labels)

print(df)
print(df.info())

high_df = df[df['Price']=="high"]
print(high_df)

print(df.describe())

print(df.isnull().sum())

print(df['Price'].unique())

df["Amount Caught"].fillna(df["Amount Caught"].mean(),inplace=True)
print(df)

df.dropna(subset=["Amount Caught"],inplace=True)
print(df)

highest_failed = df[df["Amount Failed"]>10]
print(highest_failed)

df[(df["Amount Failed"]>10) & (df["Amount Caught"]<10)]