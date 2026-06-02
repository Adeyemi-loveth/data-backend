# Use pandas: groupby, agg, pivot_table on a dataset. Answer 5 business questions about the data
import pandas as pd

data = pd.read_csv('business-operations.csv' , encoding='latin-1')
df = pd.DataFrame(data)

print(df.head())
print(f"Dataset shape: {df.shape}")
industry_df = df[(df['level'] == 1) & (df['size'] == 'total')]
debt_types = [d for d in df['description'].unique()            
              if d.startswith('Type of outstanding debt')]

debt_df = industry_df[industry_df['description'].isin(debt_types)]
q1 = (debt_df.groupby('industry')
      .agg(total_debt=('value', 'sum'),
           num_debt_types=('description', 'nunique'))
      .sort_values('total_debt', ascending=False))
 
reasons_df = industry_df[                                       
    industry_df['description'].str.startswith('Reasons not requested debt finance')
]
q2 = (reasons_df.groupby('description')
      .agg(total=('value', 'sum'))
      .sort_values('total', ascending=False))


size_df = df[(df['level'] == 0) & (df['industry'] == 'total')]
received_df = size_df[
    size_df['description'].str.startswith('Debt finance received')
]
received_df = size_df[                                         
    size_df['description'].str.startswith('Debt finance received')
]
q3 = pd.pivot_table(
    received_df,
    values='value',
    index='size',
    columns='description',
    aggfunc='sum',
    fill_value=0
)


impact_df = industry_df[
    industry_df['description'].str.startswith('Impact of not receiving full amount')
]
q4 = (impact_df.groupby(['industry', 'description'])         
      .agg(total=('value', 'sum'))
      .reset_index())
q4['description'] = q4['description'].str.replace(
    'Impact of not receiving full amount: ', '', regex=False
)
q4_pivot = pd.pivot_table(
    q4, values='total',
    index='industry', columns='description',
    aggfunc='sum', fill_value=0
).sort_values('expansion or investment put on hold', ascending=False)

advice_sought = industry_df[
    industry_df['description'] == 'Seek financial advice for debt or equity finance: yes both'
]
q5_sought = (advice_sought.groupby('industry')
             .agg(businesses_seeking_advice=('value', 'sum'))
             .sort_values('businesses_seeking_advice', ascending=False))