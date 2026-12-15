import json
new=[]
son=0
ortacha=0
with open("students.json") as f:
    student=json.load(f)
    for i in student:
       son=son+i["grade"]
       new.append({"ism": i["name"],"yosh": i["age"],"baho":i["grade"]})
eng=max(new,key=lambda x:x ["baho"])
past=min(new,key=lambda x: x ["baho"])
ortacha=son/len(student)
print("Eng Yaxshi talab:",eng["ism"],"-",eng["baho"])
print("Eng past baho:",past["ism"],"-",past["baho"])
print("Ortacha baho:", ortacha)