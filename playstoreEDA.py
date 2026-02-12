import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df =pd.read_csv("17-googleplaystore.csv")


# df.head()
# print(df.info())
# print(df.describe())
#print(df.isnull().sum())



# ~ bu işaret istedğimiz kodun tam tersini getirmek için kullanılır true ise false false ise true
#print(df[~df["Reviews"].str.isnumeric()])
# hata veren kod satırını aşşağıdaki gibi kaldırıcaz


df_clean= df.copy()

#df_clean=df_clean.drop(df_clean.index[10472])

#print(df[df["Reviews"].str.isnumeric()])
## burada ise "reviews" kolonunu veri analizini kolaylaştırmak için int türüne dönüştürdük

#df_clean["Reviews"]=df_clean["Reviews"].astype(int)

#print(df_clean.info())


#burada veriyi daha rahat anlamak için String değerleri sayısal değerlere dönüştürdük kategorik işaretler yok ettik
#df_clean["Size"]=df_clean["Size"].str.replace("M","1000")
#df_clean["Size"]=df_clean["Size"].str.replace("k","")
#df_clean["Size"]=df_clean["Size"].replace("Varies with device",np.nan)

#df_clean["Size"]=df_clean["Size"].astype(float)

#print(df_clean["Size"])

#print (df_clean["Installs"].value_counts())



###burada ise artı dolar ve virgül işaretlerini verilerden temizledik hem daha sade hemde daha anlaşılır yaptık



#chars_to_remove= ["+","$",",",]
#cols_to_clean=["Price","Installs"]


#for item in chars_to_remove:
    #for cols in cols_to_clean:
        #df_clean[cols]=df_clean[cols].str.replace(item,"")
#df_clean["Price"]=df_clean["Price"].replace("Everyone",np.nan)
#df_clean["Installs"]=df_clean["Installs"].replace("Free",np.nan)

#print (df_clean["Installs"].unique())
#print("--------------------------------------------------------")
#print (df_clean["Price"].unique())

#df_clean["Price"]=df_clean["Price"].astype(float)

#print (df_clean.info())
#print (df_clean["Installs"].unique())
#df_clean["Installs"]=df_clean["Installs"].astype(float)

#print(df_clean.info())

### şimdi ise tarihsel metinleri anlaşılır yapmak için verimizi transforme edicez


#df_clean["Last Updated"] = pd.to_datetime(df_clean["Last Updated"],errors="coerce")
#df_clean["Day"]=df_clean["Last Updated"].dt.day
#df_clean["Month"]=df_clean["Last Updated"].dt.month
#df_clean["Year"]=df_clean["Last Updated"].dt.year

#print(df_clean.info())

#### duplicates(tekrar eden yinelenen) verileri ortadan kaldırmak istiyoruz verimizi sadeleştirmek için


#print(df_clean[df_clean.duplicated('App')].shape)
#df_clean=df_clean.drop_duplicates(subset=['App'],keep='first')
#print(df_clean.shape)

#numeric_features = [feature for feature in df_clean.columns if df_clean[feature].dtype != 'object']
#categorical_features = [feature for feature in df_clean.columns if df_clean[feature].dtype == 'object']

#print(numeric_features)
#print(categorical_features)

print(df_clean.info())

