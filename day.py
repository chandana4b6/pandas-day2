import pandas as p

data=[
  {"name": "Ammu", "age": 20, "marks": 85, "department": "CSE", "city": "Hyderabad", "scholarship": True},
  {"name": "Anu", "age": 19, "marks": 78, "department": "IT", "city": "Chennai", "scholarship": False},
  {"name": "Anitha", "age": 21, "marks": 72, "department": "ECE", "city": "Bengaluru", "scholarship":False},
  {"name": "Anika", "age": 22, "marks": 91, "department": "EEE", "city": "Mumbai", "scholarship": True},
  {"name": "Anjali", "age": 20, "marks": 67, "department": "Civil", "city": "Pune", "scholarship": False},
  {"name": "Anusha", "age": 23, "marks": 88, "department": "CSE", "city": "Delhi", "scholarship": True},
  {"name": "Ammulu", "age": 18, "marks": 55, "department": "Mechanical", "city": "Hyderabad", "scholarship": False},
  {"name": "Anvee", "age": 21, "marks": 73, "department": "IT", "city": "Chennai", "scholarship": False},
  {"name": "Anvitha", "age": 20, "marks": 82, "department": "CSE", "city": "Bengaluru", "scholarship": True},
  {"name": "Anaya", "age": 19, "marks": 61, "department": "Civil", "city": "Mumbai", "scholarship": False},
  {"name": "Ankitha", "age": 22, "marks": 90, "department": "ECE", "city": "Hyderabad", "scholarship": True},
  {"name": "Amrutha", "age": 21, "marks": 76, "department": "CSE", "city": "Chennai", "scholarship": False},
  {"name": "Ameena", "age": 23, "marks": 69, "department": "Mechanical", "city": "Delhi", "scholarship": False},
  {"name": "Amala", "age": 20, "marks": 87, "department": "IT", "city": "Pune", "scholarship": True},
  {"name": "Amisha", "age": 19, "marks": 64, "department": "ECE", "city": "Mumbai", "scholarship": False},
  {"name": "Amoghna", "age": 22, "marks": 81, "department": "EEE", "city": "Hyderabad", "scholarship": True},
  {"name": "Anjana", "age": 21, "marks": 75, "department": "Civil", "city": "Bengaluru", "scholarship": False},
  {"name": "Anandi", "age": 20, "marks": 93, "department": "CSE", "city": "Delhi", "scholarship": True},
  {"name": "Antra", "age": 19, "marks": 58, "department": "IT", "city": "Chennai", "scholarship": False},
  {"name": "Anushka", "age": 22, "marks": 84, "department": "ECE", "city": "Pune", "scholarship": True}
]

df=p.DataFrame(data)
# df=
df["city"]=df["city"].str.replace(r"^Hyd.*","Hyderabad",case=False,regex=True)
def clean_bool(x):
    c=str(x).strip().lower()
    if c in["true","1","yes","t","True"]:
        return 1
    if c in ["false","0","no","n","False"]:
        return 0
df["scholarship"]=df["scholarship"].apply(clean_bool)
print(df)