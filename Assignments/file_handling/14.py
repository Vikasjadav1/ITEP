# 14. Reverse File Content

# Read file and write reversed content into another file.
data=""
with open("14.1.txt","r") as f1:
    data=f1.read()
    data=data.split()
    left=0
    right=len(data)-1
    while(left<right):
        data[left],data[right]=data[right],data[left]
        left+=1
        right-=1

with open("14.2.txt","w") as f2:
    f2.write(" ".join(data))
    print("success")



        
