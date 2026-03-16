
import pandas as pd
df=pd.read_csv("data.csv")
df["total"]=df["price"]*df["quantity"]
print(df)
df.to_csv("processed.csv",index=False)
