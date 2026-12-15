def find_top_seller(products: dict, sales: dict) -> str:
    new={}
    for i in products:
        new[i]=products[i]*sales[i]
    eng=max(new,key=new.get)
    return eng
print(find_top_seller(
    {"Olma": 5000, "Banan": 8000, "Uzum": 7000},
    {"Olma": 10,   "Banan": 5,    "Uzum": 8}
))