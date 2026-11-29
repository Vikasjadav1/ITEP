import pickle

p={
    "id":101,
    "name":"vikas",
    "contact":5244862548,
    "age":26,
    1:54
}

try:
    with open("company.pkl","a+b") as f:
        pickle.dump(p,f) 
        print("successs")
except OSError as e:
    print(e)