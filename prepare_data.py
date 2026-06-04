import pandas as pd
import re

def clean_text(text):

    text = str(text)

    text = text.lower()

    text = re.sub(r"<.*?>", "", text)

    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)

    text = " ".join(text.split())

    return text

df1 = pd.read_csv("./dataframes/phishing_email.csv")
df2 = pd.read_csv("./dataframes/CEAS_08.csv")
df3 = pd.read_csv("./dataframes/Enron.csv")
df4 = pd.read_csv("./dataframes/Ling.csv")
df5 = pd.read_csv("./dataframes/Nazario.csv")
df6 = pd.read_csv("./dataframes/Nigerian_Fraud.csv")
df7 = pd.read_csv("./dataframes/SpamAssasin.csv")

df1 = df1.rename(columns={"text_combined": "body"})

df1 = df1[["body", "label"]]
df2 = df2[["body", "label"]]
df3 = df3[["body", "label"]]
df4 = df4[["body", "label"]]
df5 = df5[["body", "label"]]
df6 = df6[["body", "label"]]
df7 = df7[["body", "label"]]

combined = pd.concat([df1,df2,df3,df4,df5,df6,df7], ignore_index=True)
combined["body"] = combined["body"].apply(clean_text)
combined.to_csv("cleaned_data.csv", index=False)

print ("cleaned_data.csv")