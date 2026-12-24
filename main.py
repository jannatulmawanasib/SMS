# 1. List
Students_list = ["Nasib", "Tiya", "Apy", "Sanju", "Tanju", "Isnia", "Faria", "Easha", "Kajol", "Israt"]

# 2. Tuple
Students_tupple = ("016..........", "Nasib@gmail.com")

# 3. Set
Students_Set = {"CSE", "EEE", "BBA"}

# 4. Dictionary
Students_Dic = {
    "Name": "Nasib",
    "Marks": "85",
    "Department": "CSE"
}

def Students():
    print("Students list Data", Students_list)
    print("Students tupple Data", Students_tupple)
    print("Students Set Data", Students_Set)
    print("Students Dictionary Data", Students_Dic)
    print("Students Dictionary Data",Students_Dic.keys())
    print("Students Dictionary Data",Students_Dic.values())
    print("Students Dictionary Data",Students_Dic.items())
    print("show",Students_Dic.get("Name","Not Found"))


Students()
