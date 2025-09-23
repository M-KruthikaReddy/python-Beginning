numbers=[1,2,4,3,2,1,1,6]
count_dict={}
for num in numbers:
    if num in count_dict:
        count_dict[num]+=1
    else:
        count_dict[num]=1
print("Repeated numbers are:")
for key,values in count_dict.items():
    if values>1:
        print(key,"=",values)