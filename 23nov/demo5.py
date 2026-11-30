#dictionary comprehension
d1={i: i**2 for i in range(1,11)}
print(d1)
keys=["a","b","c"]
values=[10,20,30]
d2={k : v for k,v in zip(keys,values)}
print(d2)