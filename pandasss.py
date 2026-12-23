import pandas as pd
dict={"name":["shreya","somya","sai"],
      "age":[19,22,17],
      "gender":["female","female","male"]}
df=pd.DataFrame(dict)
print(df)
d={1:'a',2:'b',3:'c'}
ser=pd.Series(d)
print(ser)
print(df.ndim)
print(df.shape)
print(df.index)
print(df.to_numpy)


