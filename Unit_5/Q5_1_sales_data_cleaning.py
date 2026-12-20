# Unit 5 - Q5.1: Sales data cleaning and analysis
import pandas as pd
import numpy as np
df=pd.DataFrame({"Region":["North","South","East","West","North","South"],
 "Product":["Mouse","Rice","Shirt","Keyboard","Oil","Jeans"],
 "Units":[3,5,np.nan,1,4,2],"Price":[500,700,900,1200,np.nan,1400]})
df.loc[len(df)]=df.iloc[0] # duplicate for cleaning demonstration
df=df.drop_duplicates().copy()
df["Units"]=df["Units"].fillna(df["Units"].median())
df["Price"]=df["Price"].fillna(df["Price"].median())
df["Sales"]=df["Units"]*df["Price"]
print("Cleaned data:\\n",df)
print("\\nRegion summary:\\n",df.groupby("Region")["Sales"].agg(["sum","mean","count"]))
print("\\nDescription:\\n",df.describe())
df.to_csv("cleaned_sales.csv",index=False)
