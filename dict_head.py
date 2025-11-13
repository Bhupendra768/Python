import pandas as pd
path = r'C:\Users\bhupendra.kumar\Desktop\test1.xlsx'
dr = pd.read_excel(path, sheet_name = 'company_data')
print(dr.head(10))


##my_dict = dict(zip(dr['Incorrect_Company_Name'], dr['Correct_Company_Name']))
##print(my_dict)

##df = pd.DataFrame(my_dict)
##print(df.head(10))

##for (k, v) in my_dict.items():
##    print(f'{k} ---> {v}')
