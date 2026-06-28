import pandas as pd
data = {"name": ['ali', 'thousif', 'haider', 'arman', 'azeem', 'sameer', 'shankar', 'hari', 'kaif', 'waseem'],
        'age': [20, 21, 22, 24, 19, 22, 51, 44, 23, 16],
        'job': ['moulana', 'engineer', 'moulana', 'labour', 'software', 'labour', 'govt', 'finance', 'electrical',
                'faltu']}
while True:
    print("1.add,2.search,3.delete,4.check,5.exit")
    modi = int(input(""))
    if (modi == 1):
        name = input("enter name you want to add").lower()
        age = int(input("enter age"))
        job = input("enter a job").lower()
        data['name'].append(name)
        data['age'].append(age)
        data['job'].append(job)
        print(F"name you added : {data['name'][len(data['name']) - 1]}, age you added : {data['age'][len(data['age']) - 1]}, jod you added : {data['job'][len(data['job']) - 1]}")
    elif (modi == 2):
        name = input("enter name you want to search").lower()
        for i in range(0, len(data['name'])):
            if (data['name'][i] == name):
                print(f"name : {data['name'][i]},age : {data['age'][i]},jod : {data['job'][i]}")
                break
            elif (i == len(data['name']) - 1):
                print("not they")
    elif (modi == 3):
        name = input("enter name you want to delete").lower()
        if name in data['name']:
            indexof = data['name'].index(name)
            remn = data['name'].pop(indexof)
            remag = data['age'].pop(indexof)
            remjob = data['job'].pop(indexof)
            print(f"deleted: click 4 to check the data ")
        else:
            print(f"{name},not founded")

    elif (modi == 4):
        df=pd.DataFrame(data)
        print(df)
    elif (modi > 5 or modi < 1):
        print("chosse within range")
    elif (modi == 5):
        print("bye")
        break

