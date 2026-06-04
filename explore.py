import pandas as pd 

df = pd.read_csv("./dataframes/phishing_email.csv")

print(df.head())
print(df.columns.tolist())
print(df.shape)
print(df["label"].value_counts())

df = pd.read_csv("./dataframes/CEAS_08.csv")

print(df.head())
print(df.columns.tolist())
print(df.shape)
print(df["label"].value_counts())

df = pd.read_csv("./dataframes/Enron.csv")

print(df.head())
print(df.columns.tolist())
print(df.shape)
print(df["label"].value_counts())

df = pd.read_csv("./dataframes/Ling.csv")

print(df.head())
print(df.columns.tolist())
print(df.shape)
print(df["label"].value_counts())

df = pd.read_csv("./dataframes/Nazario.csv")

print(df.head())
print(df.columns.tolist())
print(df.shape)
print(df["label"].value_counts())

df = pd.read_csv("./dataframes/Nigerian_Fraud.csv")

print(df.head())
print(df.columns.tolist())
print(df.shape)
print(df["label"].value_counts())

df = pd.read_csv("./dataframes/SpamAssasin.csv")

print(df.head())
print(df.columns.tolist())
print(df.shape)
print(df["label"].value_counts())

