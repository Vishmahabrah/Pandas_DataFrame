#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
emt_df=pd.DataFrame()
print(emt_df)


# In[2]:


list = ['a','b','c']
print(list)


# In[4]:


df1= pd.DataFrame(list)
print(df1)


# In[5]:


df1


# In[6]:


ls_of_ls = [[1,2,3,4],[2,3,4,5],[5,6,7,8]]
print(ls_of_ls)


# In[25]:


df2=pd.DataFrame(ls_of_ls) # list of list data frame
print(df2)


# In[26]:


df2


# In[27]:


dict = {'ID':[11,22,33,44,55]}
print(dict)


# In[28]:


df3=pd.DataFrame(dict) # dict convert to dataFrame
df3


# In[29]:


dict1 = {'ID':[11,22,33,44],'PR':[55,66,77,88]} #Dictionary to Dataframe conversion
dict1


# In[30]:


ls_dict=[{'a':1,'b':2,'c':3},{'a':5,'b':7,'c':9}]
df5=pd.DataFrame(ls_dict)
df5


# In[31]:


dict_sr={'ID':pd.Series([1,2,3,9,10]),'SN':pd.Series([111,222,333,444])}
df5=pd.DataFrame(dict_sr)
df5


# In[ ]:





# In[ ]:




