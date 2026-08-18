import numpy as np

arr = np.array([[1,2,3], [4,5,6], [7,8,9]])
print(arr)
print(np.sum(arr))
sum_of_column = np.sum(arr, axis =0)
print(sum_of_column)
sum_of_row = np.sum(arr, axis =1)
print(sum_of_row)

arr3D = np.array([[[1,2], [3,4], [5,6]], [[7,8], [9,10], [11, 12]]])
print(arr3D, arr3D.shape)
#indexing
print(arr3D[1,1,0])

#slicing
arr3D[:,0,:] = 99
print(arr3D)

import pandas as pd

df = pd.read_csv("employee_data.csv")

df.groupby("country")["income"].mean()
df.groupby("country")["income"].min()
df.groupby("country")["income"].max()

df.groupby("gender")["income"].mean()

df.groupby("country")["income"].agg(["mean","max","min"])
df.groupby("country")["income"].aggregate(avg_salary="mean",max_salary="max",min_salary="min")

#melt and pivot
df=pd.DataFrame({
"country" : ["USA","USA","INDIA","INDIA"],
"Year" : [2020,2021,2020,2021],
"Sales" :[100,120,90,110],
"Profit" :[20,25,18,22],
"tax" : [10,20,30,40]})

melted_df = df.melt(
    id_vars = ["country","Year"],
    value_vars = ["Sales","Profit","tax"],
    var_name= "metrics",
    value_name="values" 
)

df=pd.read_csv("employee_data.csv")
df["age"].hist()


df.plot(kind="scatter",x="age",y="income")

df_customer=pd.DataFrame({
    "customer_id" : [1,2,3,4],
    "name" : ["bob","charlie","alice","eve"]})

df_orders=pd.DataFrame({
    "order_id"  : [101,102,103,104],
    "customer_id" : [2,1,4,5],
    "amount" : [250,120,300,180]})
pd.merge(df_customer,df_orders,on="customer_id")
pd.merge(df_customer,df_orders,on="customer_id",how="left")
pd.merge(df_customer,df_orders,on="customer_id",how="right")
pd.merge(df_customer,df_orders,on="customer_id",how="outer")
df_customer
df_orders

df1 = pd.DataFrame({
    "id" : [1,2,3],
    "name" :["adam","eve","bob"]})

df2 = pd.DataFrame({
    "id" : [4,5,6],
    "name" :["charlie","gillent","fester"]})
pd.concat([df1,df2])
pd.concat([df1,df2], ignore_index=True)
pd.concat([df1,df2], axis=1)