#python + sql+ excel
import pandas as pd
from sqlalchemy import create_engine

df = pd.read_csv('project 2_cleaned.csv')
print(df)

engine = create_engine('mysql+pymysql://root:mp200516@localhost:3306/salesdb')
df.to_sql(name='sales_data',con=engine,if_exists='replace',index = False)
