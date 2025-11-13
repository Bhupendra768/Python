import os
os.system('py -m pip install pandas numpy openpyxl')
import pandas as pd
import json
##import numpy
##import openpyxl

##print(pandas.__version__)
##print(numpy.__version__)
##print(openpyxl.__version__)

Chemical_Pricing_Range = '[{"PID":"1","RID":"4"},{"PID":"1","RID":"2"},{"PID":"1","RID":"1"},{"PID":"2","RID":"1"},{"PID":"2","RID":"2"},{"PID":"2","RID":"4"},{"PID":"9","RID":"2"},{"PID":"9","RID":"1"},{"PID":"10","RID":"2"},{"PID":"10","RID":"1"},{"PID":"11","RID":"4"},{"PID":"11","RID":"2"},{"PID":"11","RID":"1"},{"PID":"20","RID":"1"},{"PID":"20","RID":"4"},{"PID":"20","RID":"2"},{"PID":"22","RID":"1"},{"PID":"22","RID":"4"},{"PID":"22","RID":"2"},{"PID":"34","RID":"1"},{"PID":"34","RID":"2"},{"PID":"34","RID":"4"},{"PID":"36","RID":"4"},{"PID":"36","RID":"2"},{"PID":"36","RID":"1"},{"PID":"46","RID":"1"},{"PID":"46","RID":"2"},{"PID":"71","RID":"1"},{"PID":"71","RID":"2"},{"PID":"77","RID":"2"},{"PID":"77","RID":"1"},{"PID":"80","RID":"1"},{"PID":"80","RID":"2"},{"PID":"81","RID":"2"},{"PID":"81","RID":"4"},{"PID":"81","RID":"1"},{"PID":"103","RID":"1"},{"PID":"103","RID":"4"},{"PID":"103","RID":"2"},{"PID":"126","RID":"1"},{"PID":"126","RID":"2"},{"PID":"128","RID":"2"},{"PID":"128","RID":"1"},{"PID":"138","RID":"2"},{"PID":"138","RID":"1"},{"PID":"138","RID":"4"},{"PID":"141","RID":"4"},{"PID":"141","RID":"2"},{"PID":"141","RID":"1"},{"PID":"145","RID":"2"},{"PID":"145","RID":"1"},{"PID":"145","RID":"4"},{"PID":"155","RID":"2"},{"PID":"155","RID":"1"},{"PID":"157","RID":"1"},{"PID":"157","RID":"4"},{"PID":"157","RID":"2"},{"PID":"167","RID":"2"},{"PID":"167","RID":"1"},{"PID":"182","RID":"1"},{"PID":"182","RID":"2"},{"PID":"183","RID":"1"},{"PID":"183","RID":"2"},{"PID":"183","RID":"4"},{"PID":"199","RID":"1"},{"PID":"199","RID":"2"},{"PID":"199","RID":"4"},{"PID":"200","RID":"1"},{"PID":"200","RID":"2"},{"PID":"200","RID":"4"},{"PID":"239","RID":"2"},{"PID":"239","RID":"1"},{"PID":"239","RID":"4"},{"PID":"245","RID":"1"},{"PID":"245","RID":"2"},{"PID":"256","RID":"4"},{"PID":"256","RID":"2"},{"PID":"256","RID":"1"},{"PID":"257","RID":"1"},{"PID":"257","RID":"4"},{"PID":"257","RID":"2"},{"PID":"307","RID":"2"},{"PID":"307","RID":"1"},{"PID":"307","RID":"4"},{"PID":"349","RID":"1"},{"PID":"349","RID":"2"},{"PID":"349","RID":"4"},{"PID":"353","RID":"2"},{"PID":"353","RID":"1"},{"PID":"368","RID":"1"},{"PID":"368","RID":"2"},{"PID":"368","RID":"4"},{"PID":"370","RID":"2"},{"PID":"370","RID":"1"},{"PID":"407","RID":"2"},{"PID":"407","RID":"1"},{"PID":"420","RID":"2"},{"PID":"420","RID":"1"},{"PID":"533","RID":"2"},{"PID":"533","RID":"1"},{"PID":"563","RID":"1"},{"PID":"563","RID":"2"},{"PID":"604","RID":"4"},{"PID":"604","RID":"1"},{"PID":"604","RID":"2"},{"PID":"616","RID":"2"},{"PID":"616","RID":"1"},{"PID":"631","RID":"1"},{"PID":"631","RID":"2"},{"PID":"664","RID":"1"},{"PID":"664","RID":"2"},{"PID":"695","RID":"1"},{"PID":"695","RID":"2"},{"PID":"725","RID":"1"},{"PID":"725","RID":"2"},{"PID":"767","RID":"1"},{"PID":"767","RID":"2"}]'
pricing_data = json.loads(Chemical_Pricing_Range)

##print(pricing_data)

dict1 = {}
for item in pricing_data:
    pid = item["PID"]
    rid = item["RID"]
    dict1.setdefault(pid, []).append(rid)
    
##print(dict1)
    
list = []
for pid, rid_list in dict1.items():
    for rid in rid_list:
        t = (pid, rid)
        list.append(t)
        
##print(list)

df = pd.DataFrame(list, columns = ["Pid", "Rid"])
print(df.head(10))
