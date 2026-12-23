Pandas is the standard Python library for working with tabular data. You use it to load, clean, filter, transform, group, and combine datasets. A `DataFrame` is a table, and a `Series` is a single column.

## Install and import

```bash
pip install pandas
```

```python
import pandas as pd
```

## Creating data

```python
s = pd.Series(, index=["a", "b", "c"])[10][20][30]

df = pd.DataFrame({
    "name": ["Asha", "Ravi", "Meera"],
    "age":,[25][28][32]
    "city": ["Delhi", "Mumbai", "Pune"]
})
```

## Loading and saving

```python
df = pd.read_csv("data.csv")
df = pd.read_excel("data.xlsx", sheet_name="Sheet1")
df = pd.read_json("data.json")

df.to_csv("output.csv", index=False)
df.to_excel("output.xlsx", index=False)
```

`index=False` prevents pandas from writing its internal row numbers as a column.

## Inspecting a DataFrame

```python
df.head()          # first 5 rows
df.tail(3)         # last 3 rows
df.shape           # (rows, columns)
df.columns         # column names
df.dtypes          # data type of each column
df.info()          # columns, types, non-null counts
df.describe()      # summary statistics for numeric columns
df.isnull().sum()  # missing values per column
```

`describe()` summarizes numeric columns and returns a DataFrame you can inspect or save.

## Selecting columns and rows

```python
df["age"]              # one column as a Series
df[["name", "age"]]    # multiple columns as a DataFrame

df.loc              # row by label[0]
df.iloc             # row by position[0]
df.loc[0, "name"]      # specific value by label
df.iloc          # specific value by position[0][1]
df.loc[0:2, ["name", "city"]]
```

Use `loc` when you know the row or column label. Use `iloc` when you know the numeric position.

## Filtering rows

```python
df[df["age"] > 28]
df[(df["age"] > 25) & (df["city"] == "Pune")]
df[df["city"].isin(["Delhi", "Mumbai"])]
df[df["name"].str.startswith("A")]
```

Use `&` for AND, `|` for OR, and wrap each condition in parentheses.

## Adding and changing columns

```python
df["age_after_5"] = df["age"] + 5
df["is_senior"] = df["age"] >= 30
df["city_upper"] = df["city"].str.upper()

df.rename(columns={"name": "full_name"}, inplace=True)
df.drop(columns=["is_senior"], inplace=True)
```

Most pandas methods return a new DataFrame. Use `inplace=True` only when you intentionally want to modify the existing one.

## Sorting

```python
df.sort_values("age")
df.sort_values("age", ascending=False)
df.sort_values(["city", "age"], ascending=[True, False])
```

## Missing values

```python
df.isnull().sum()
df.dropna()                          # drop rows with any missing value
df.dropna(subset=["age"])            # drop only if age is missing
df.fillna(0)                         # replace missing values
df["age"].fillna(df["age"].mean())   # fill with column mean
```

## Grouping and aggregation

```python
df.groupby("city")["age"].mean()
df.groupby("city")["age"].agg(["count", "mean", "max"])

df.groupby("city").agg({
    "age": "mean",
    "name": "count"
})
```

`groupby` splits rows into groups, applies a calculation, and combines the results.

## Merging and concatenating

```python
orders = pd.DataFrame({
    "order_id":,[1][2][3]
    "customer_id":,[10][11]
    "amount":[150][250][400]
})

customers = pd.DataFrame({
    "customer_id":,[10][11]
    "name": ["Asha", "Ravi"]
})

merged = orders.merge(customers, on="customer_id", how="left")

pd.concat([df1, df2], ignore_index=True)
```

`merge` works like a SQL join. `how` can be `"inner"`, `"left"`, `"right"`, or `"outer"`.

## String operations

```python
df["city"].str.lower()
df["name"].str.contains("a")
df["name"].str.replace("a", "@")
df["name"].str.split(" ")
df["name"].str.len()
```

## Dates

```python
df["date"] = pd.to_datetime(df["date"])
df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
df["day"] = df["date"].dt.day
```

## Complete example

```python
import pandas as pd

df = pd.read_csv("sales.csv", parse_dates=["date"])

df = df.dropna(subset=["amount"])
df["month"] = df["date"].dt.to_period("M")

summary = (
    df.groupby(["month", "region"])
      .agg(total_sales=("amount", "sum"),
           orders=("order_id", "count"))
      .reset_index()
      .sort_values("total_sales", ascending=False)
)

top_regions = summary[summary["total_sales"] > 10000]
print(top_regions.head())

top_regions.to_csv("top_regions.csv", index=False)
```

This workflow covers the common pandas cycle: load data, inspect it, clean missing values, create columns, group and aggregate, filter results, and export.