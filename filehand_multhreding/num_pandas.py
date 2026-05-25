import numpy as np
import pandas as pd

print("NUMPY")

# a = np.array([[1, 2, 3]])
# print(a)
# b = np.zeros((2,2))
# print(b)
# c = np.ones((2,2))
# print(c)
# d = np.eye(3)

# e = np.arange(0, 10, 2)    #strting,ending,step
#
# f = np.linspace(0, 1, 2)
#
# g = np.random.rand(2, 2)
# print(g)
# h = np.random.randint(1, 10, (2, 2))
# print(h)
# print(a.shape, a.ndim, a.dtype, a.size)
# arr = np.array([[1,2,3],[4,5,6]])
# print(arr)
# print(arr[0,1])
# print(arr[:,1])
#
# x = np.arange(6)
# print(x)
# print(x.reshape(2,3))
# print(x.flatten())
#
#
#
# a = np.array([1,2,3])
# b = np.array([4,5,6])
# #
# print(a + b)
# print(a * b)
# print(np.dot(a, b))
# print(np.sqrt(a))
# print(np.exp(a))
# print(np.log(a))
#
#
#
# arr = np.array([[1,20,3],[4,0,6]])
# print(np.sum(arr))
# print(np.mean(arr))
# print(np.std(arr))
# print(np.min(arr))
# print(np.max(arr))
# print(np.argmin(arr))
# print(np.argmax(arr))
#
#
#
# arr = np.array([[1,2],[3,4]])
# print(arr + 10)
#
#
# arr = np.array([1,2,3,4,5])
# print(arr[arr > 3])
#
#
#
# a = np.array([1,2])
# b = np.array([3,4])
# print(np.vstack((a,b)))
# print(np.hstack((a,b)))
# print(np.split(np.array([1,2,3,4]),2))
#
#
#
#
# mat = np.array([[1,2],[3,4]])
# print(np.linalg.inv(mat))
# print(np.linalg.det(mat))
# print(np.linalg.eig(mat))

# print("PANDAS")
#
#
# s = pd.Series([10,20,30])
# df = pd.DataFrame({
#     "A":[1,2,3],
#     "B":[4,5,6]
# })
#
#
# print(df.head())
# print(df.tail())
# print(df.info())
# print(df.describe())
#
# print(df["A"])
# print(df.loc[0])
# print(df.iloc[0])
#
#
# print(df[df["A"] > 1])
#
# df["C"] = df["A"] + df["B"]
#
#
# df = df.drop("C", axis=1)
# print(df.sort_values("A"))
#
# df2 = pd.DataFrame({
#     "team":["A","A","B","B"],
#     "score":[10,20,30,40]
# })
#
# print(df2.groupby("team").sum())
#
#
# left = pd.DataFrame({"id":[1,2], "val":[10,20]})
# right = pd.DataFrame({"id":[1,2], "val2":[100,200]})
#
# print(pd.merge(left, right, on="id"))
#
# df = pd.DataFrame({"A":[1,None,3]})
# print(df.isnull())
# print(df.fillna(0))
# print(df.dropna())
#
# df = pd.DataFrame({"A":[1,2,3]})
# print(df["A"].apply(lambda x: x*2))
#
#
# df = pd.DataFrame({"name":["a","b","c"]})
# print(df["name"].str.upper())
#
# dates = pd.date_range("2024-01-01", periods=3)
# df = pd.DataFrame({"date":dates})
# print(df["date"].dt.year)
#
#
#
# df = pd.DataFrame({
#     "A":["foo","foo","bar"],
#     "B":["one","two","one"],
#     "C":[1,2,3]
# })
#
# print(pd.pivot_table(df, values="C", index="A", columns="B"))
#
#
#
# df.to_csv("test.csv", index=False)
# df2 = pd.read_csv("test.csv")
# print(df2)
#
# print("\nEND ")