import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("data of gurugram real Estate.csv")
df.head()

#data cleanning
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
print(df.columns.to_list())
df= df.drop_duplicates()

#numerical columns cleaning
df["price"] = df["price"].astype(str).str.replace(",", "").astype(float)
print(df["price"])
df["area"] = df["area"].astype(str).str.replace(",", "").astype(int)
df["rate_per_sqft"] = df["rate_per_sqft"].astype(str).str.replace(",", "").astype(float)
print(df["rate_per_sqft"])
#categorical columns cleaning
df["status"] = df["status"].str.strip().str.lower()
df["rera_approval"] = df["rera_approval"].str.strip().str.lower().map({"approved by rera": True, "not approved by rera": False}
)
print(df["rera_approval"])
df["flat_type"] = df["flat_type"].str.strip().str.lower()
df= df.drop_duplicates()
# print (df.info())
# print(df)
#whic is the costliest flat in the dataset
costliest_flat=df.loc[df["price"].idxmax()]

'''
let print the ouput as a one sentence
price                                1226300000.0
status                              ready to move
area                                        16500
rate_per_sqft                             74323.0
property_type    6 BHK Apartment in DLF Camellias
locality                                Sector 42
builder_name                    Provident Capital
rera_approval                               False
bhk_count                                       6
society                             DLF Camellias
company_name                                  DLF
flat_type                               apartment'''

print(f"The costliest flat in the dataset is a {costliest_flat['bhk_count']} BHK {costliest_flat['flat_type']} located in {costliest_flat['locality']} with a price of {costliest_flat['price']}.")
#which locality has the highest average price 

highest_avg_price_locality= df.groupby('locality')['price'].mean().idxmax()
print(f"the locality with the hughest average price is {highest_avg_price_locality}.")
#which locality has the highest rate pe square foot
highest_rate_per_sqft_locality= df.groupby('locality')['rate_per_sqft'].mean().idxmax()
print(f"the locality with the highest rate per square foot is {highest_rate_per_sqft_locality}.")
# do ready to move properties cost more than under construction properties
ready_to_move_avg_price = df[df['status'] == 'ready to move']['price'].mean()
under_construction_avg_price = df[df['status'] == 'under construction']['price'].mean()
if ready_to_move_avg_price > under_construction_avg_price:          
    print("Ready to move properties cost more than under construction properties.") 
else: 
    print("Under construction properties cost more than ready to move properties.")         
#  do RERA approved properties cost more than non-approved properties
rera_approved_avg_price = df[df['rera_approval'] == True]['price'].mean()
non_rera_approved_avg_price = df[df['rera_approval'] == False]['price'].mean()
if rera_approved_avg_price > non_rera_approved_avg_price:
    print("RERA approved properties cost more than non-approved properties.") 
else:
    print("Non-approved properties cost more than RERA approved properties.")     
    #  how does area impact price?
sns.scatterplot(data=df, x='area', y='price')
plt.savefig("Scatter_plot.png")
plt.show()
    #  which bhk configuration is the most expensive on average?
most_expensive_bhk = df.groupby('bhk_count')['rate_per_sqft'].mean().idxmax()
print(f"The most expensive BHK configuration on average is {most_expensive_bhk} BHK.")
    #  which property type is the most expensive on average?
most_expensive_property_type = df.groupby('property_type')['rate_per_sqft'].mean().idxmax()
print(f"The most expensive property type on average is {most_expensive_property_type}.")
    #  do certain builders charge more than others?
most_expensive_builder = df.groupby('builder_name')['rate_per_sqft'].mean().idxmax()
print(f"The builder that charges the most on average is {most_expensive_builder}.")
    # are larger homes more expensive on a per square foot basis?
sns.scatterplot(data=df, x='area', y='rate_per_sqft')
plt.savefig("scatter_plot2.png")
plt.show()
