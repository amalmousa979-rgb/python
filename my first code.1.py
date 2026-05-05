
db=[["Ali","CH",5],["Sara","PH",2],["Asem","AI",4]]
print("---Add enformicion---")
name= input("الاسم:")
spec= input("التخصص:")
count= int(input("عدد الابحاث:"))

db.append([name,spec,count])

print("/n---(3ابحاث <)الباحثون المتميزون---")
for row in db:
    if row[2] >3:
        print(row[0])

print("/n---استعلام سريع---")
i =len(input("(3-0)ادخل رقم الفهرس:"))
if i<len(db):
    print("البيانات هي:",db[i])
else:
    print("خطأ:الرقم خارج النطاق")
    