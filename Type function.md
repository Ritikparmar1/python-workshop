Type function
It is library function of python used to check datatype of any reference (variable).
syntax
returns datatype=type(reference_name)

input():- it is library function of python used to take input from user at runtime(dynamically).
syntax
return stringvalue=input("statement")

Type casting
it is mechanism by which we can convert from one datatype to another datatype
for type casting python provides function.

1. int():- numerical string/float to int
2. float():-numerical string/int to float
3. str():-int/float to string

Operators:- 3. relational or comparison operator
<,>,>=,<=,==,!=

4. logical operator
1. and :- minimum 2 condition must be given and all the given condition must be true
1. or:- minimum 2 condition must be given and from all the given condition only one must be true
1. not:- minimum 1 condition must be given and it set true to false and false to true

id():- its predefined function or python. it returns unique memory address of given reference(variable)
id values always unique during the lifecycle of program.
syntax
return address=id(reference_name)

5. identity operator
   identity operator used to compare address of given references.
1. is
   if both references addresses are same it return true otherwise false
1. is not
   if both references addresses are different it return true otherwise false

1. Membership operator
   it is used to search given data in a collection.
1. in:- if search data is exists it return true otherwise false.
1. not in:- if search data does not exist it return true otherwise false.

7.Bitwise operator
& bitwise and
| bitwise or
^ bitwise xor
<< bitwise left shift

> > bitwise right shift
> > ~ bitwise not

2.Assignment + Bitwise operator
&= bitwise and assign
|= bitwise or assign
^= bitwise xor assign
<<= bitwise left shift assign

> > = bitwise right shift assign
> > note:- bitwise not assign is not in python

Control Structure:-
it shows execution flow of program.
types of control structure
1.conditional control structure
1 if statement:-
sytax
if(conditions):
#logic statement

ladder if
syntax
if(condition):
#Logic or statements
elif(conditions): -> can be repeated depends program need
#logic or statements
else: ->write one time
#logic or statements

3.loop or repetative control structure

1. while loop
   syntax
   start value/initialization
   while(condition):
   #logic or statement
   increment/decrement

2 for in loop
syntax
1.for reference in collection:
#logic or statement
2.for reference in range(start,stop-1,step):
#Logic or statement
range() is a predefined function in python.
1.start default value is 0 2. stop runs n-1
3.step default value is increment by 1

Break Statement:
break statement is used to terminate a process when the given condition is satisfied

continue statement :- only skip the value from the process when the given condition is satisfied and rest of the process will run as same as

exit function:-
it is a predefined function of python which terminate a program with or without passing condition for using this function use the module - sys module for using this function first input sys module

fabonacci series
0 1 1 2 3 5............n

ASCII
Ord() it returns ascii value of given character or symbol
print(ord("a"))

chr() it return char value of given ascii code
print(chr("30"))

pass statement:-
if you dont wont to right any logic then use pass as a null statement inside the indented block
ex.
for i in range(97,123):
pass
print("hi")

nested for in loop
a loop within a loop is called nested for in loop.
syntax
#outer loop->for rows
for references in range(start,stop-1,step):
#inner loop->fpr columns
for refernces in range(start,stop-1, step):
#logic or statement
==================================================================================================================
02 November

List:-
python lists are just like dynamically sized arrays declared in ohter languages.in simple langauge, a python list is a collection of data enclosed in [] and separated by commas.
1.python list define in [] brackets.
2.list is collection of similar+different-different data type values
3.list is mutable(changeble)in nature.
4.list is ordered(default index start with0)
5.it allow duplicate elements.
6.list isalso a constuctor in python
7.its dybnamic in nature. no need to defined size in prior
syntax
ref_var_name=[value1,value2,valueN........]
exp. a=[11,12,13]
==============================================================================================
methods:-

1.append()

2.pop()
this method remove the element from the list at the end/last position.
its use with or without passing arguments.
syntax listname.pop()or llistname.pop(index)
3.remove()
for remove an element from the list.
syntax
listname.remove(value)

4.sort()
arrange list element in ascending order.
syntax
listname.sort()
for descending order write
listname.sort(reverse=True)

5.reverse()
arrange list element in reverse order.
syntax
listname.reverse()

insert()
this method insert new element at specified index position.
syntax
listname.insert(index,value)

note:- if the given index is not found it will not generate exception, it will add the element at the end of the list.

count()
this function count duplicate element in a given list.
return intformat=listname.count(value)

clear()
for clear an existing list data.after clear list structure will be exists.
syntax
listname.clear()

copy()
it will create a new list form the existing list data.
syntax
varname=listname.copy()

index()
return index of specified value.
syntax
return index=listname.indes(value)

extend()
add elements from another list.
syntax
listname1.extend(listname2)

del
del is a reserve word or keyword for delete any reference(or de-allocate an existing reference from memory permanently).
syntax
del ref_var_name
==========================================================================================
03 november
Tuple:-
tuple is collection of same + diff- diff data types value

1. tuple is also a constructor
2. tuple is immutable and unchanged in nature
3. tuple is same as list in terms of ordered, indexing and allow duplicate element
   syntax
   ref_var_name=(value1,value2,....)

packing in tuple
the process of assigning values to a tuple is knwon as packing.pass multiple values to a single variable (\*args).
exp.
reference=(value1, value2,.........)

unpacking in tuple
to extract the values of the tuple into a single variable is called unpacking.
syntax
(value1,value2,.........)=reference name

# note:- the number of variables must match the number of values in the tuple, if noy you must use an asterisk to collect he remaining values as a list

string function for check valid format
1.isalpha():-to check the string contain alphabates or not
2.isupper():- to check string is in uppercase format or not
3.isnumeric():- to chekc string contain numbers or not
4.isalnum():- to checks aphabates+number values
5.islower():- to check string is in lowercase format or not

# these all 5 function return type is in boolean format either true or false

function is a block or statement used to design for specific task
their are two type of function in python
1.library function-predifine,maitain or system define finction (all are name are synonmys )
a function which is already available in python library is called library function we can use this function as per our program need but we can not change its defination
ex. print(),type(),input(),int(),float(),str()etc are the type of predifine funtion
2.userdefine function
a function as per our program need is called user define function and also called customize funtion
type of user define funtion:-
1.no return type no argument list function
syntax
stepI function defination
def functionname();
#write logic here
stepII function calling
functionname()
2.no return type with passing argument with list function
syntax
step I fuction defination
def functionname(variable)
#write logic here
step II function calling
functionname(value/variable)
==============================================================================================================================
String is a collection of alphabates, numbers and symbols.python does not support char datatype.single char/multiple char specified in double quotes, called string.
=> string is ordered in nanture. default indesing start with ""
=>string is immutable/unchangeble in nature.
=>string beloongs to wrapper class<class:str>
===========================================================
string function/methods:
1 upper():- to convert any string to upperscase
2 lower():- to convert any string to lowercase
3 capitalize():- Capitalize only the very first character.
4 title():- Capitalize the first letter of every word.
5 swapcase():-inverts uppercase to lowercase and vice versa
6 strip():- remove left+right whitespaces.
sytax
var refname=str.strip()
7 replace():- replaces old string with new string.
syntax
var refname=strname.replace(oldstring,newstring,count)
here count parameter is optional.
8.split():- for spilt the string at specified position.
syntax
return list=strname.split(delimeter)
9 join():- joins elements of an iterable into a single string.
syntax: separator.join(iterable)
exp.words=["Python","is","easy"]
print("-".join(words))
10 find():- returns the index of the first occurence of a substring. returns-1 if the substring is not found.
Syntax: string_name.find(substring)
exp.
text="Learn Python"
print(text.find("Python"))
11 count():- Returns the number of times substring appears in the str
string function for check valid format

1. isalpha():- to check the string contain alphabates or not
2. isupper():- to check the string is in uppercase format or not
3. isnumeric():- to check string contain numbers or not
   4.is
   ============================================================

Set:- It is collection of multiple values(same+different types).
->it belongs to wrapper class <class:set>
->set is also a constructor in python -set()
->its mutable/unchangable in nature
->its unordered in nature.
->its use in hash table.
->set is a collection of unique data.not allow duplicate elements.
syntax
referencesname={value1,value2,value3.......}
=================================================================
set methods
1.add():-to add new element in existing set
syntax
setname.add(newdata)
2.pop():-not preferable om case of set becauseset is unordered so which element is pop we never know.
syntax setname.pop()
3.remove():- remove the specified element from existing set,if element is not found this function will generate an exception "Keyerror".
syntax
setname.remove(value)
4.discard():-remove the specified element from existing set, if element is not found this funtion will not generate an exception.
syntax
setname.discard(value) 5. clear():-for clear/remove all data but structure not remove.
sytanx
setname.clear()
6.difference():-differnece function show the unique element of first specified set(base set).
exp.
s3=s1.difference(s2)
or
exp. s3=s1-s2
7.intersection():-intersection function show the common element of both specified set.
exp.
s3=s1.intersection(s2)
or
exp.
s3=s1&s2
8.union():-combine set element and store in 3rd set but duplicate element add one time.
exp. s3=s1.union(s2)
or
exp. s3=s1 |s2

9.update():- for update an existing set by another set.
exp.
set1.update(set2)
=============================================================================
Del keyword
Del keyword is use to delete a reference.
it deallocate reference permanently from memory.
==============================
Dictionary
its a collection of similar+different-different data types values.
it store data in key+value pair format
key data type can be integer or string
key value must be unique
its belongs to wrapper calss <class:dict>
dictionary is ordered collection of element.
its muable or chageble in nature
syntax
ref_var_name={"key1":value,"key2":value.....}

# double quotes use only in case of strin datatpye

=========================================================================================================
Methods of dictionary

---

1.update():- for add new element in existing dictionary in key and value pair format. if key is already exists it only modify the value.
syntax
dictname.update({key:value})
2.keys():-it returns all keys of dictionary.
syntax dictname.keys()
3.values():- returns a list of all the values available in a given dictionary.
syntax dictname.values()
4.items():-return the list with all dictionary key with values.
syntax dictname.items()
5.pop():-removes the specified element from the dictionary on the basis of key.
syntax
dict.pop("key")
6.popitem():-removes the last inserted key-value pair from the dictionary and returns ita as tuple.
syntax
dict.popitem()

7.get():-returns the value for the given key.
syntax
return value=dictname.get()
8.copy():-returns a shallow copy of original dictionary,new/copy dictionary willl not affect by this.
syntax
refrencename=dictname.copy()
9.clear():-removes all the elements from the dictionary structure remains same.
syntax
dict.clear()
==================================================================================================================
Shallow Copy:- shallow copy create a new object but retain reference to the object.
Contained within the oringinal. it only copys the top level structure without duplicating nested elements.
add module-import copy
copy module provides a method copy()
syntax reference=copy.copy(reference)
Note:-modifying shallow copyies are also reflected in oringinal reference.
1.faster and consume less memory overhead
=============================================================================================================
Deepcopy:- creates a new component object before inserting of the items/data found in the original.it perform copy in recursive manner.Any changes medo of to a copy of the object do not reflect in the oringinal object
syntax reference=copy.deepcopy(references)
Note: 1.slower as compare to copy() 2. higher memory overhead
=============================================================================================================
7.keyword argument list function:-
In this type of function we can pass data without index and at the time of recieving we can use same name index
===========================================================================
Module in python:-
a module is simply a python file containing python code. inside module file we can define functions, classes,and variables that can be used in other python programs.modyle file name extension is".py"

types of modules

1. custome mocule/user defined module
   a module which is design as per our program needs called user defined module.
   2.predefined/built-in.system defined module a module which is already available in python library called predefined module.
   exp. copy,sys,math,keyword,os,date,time etc.
   this module file is access on other file using
   1.import keyword
   2.as keyword for renaming a module
2. # from keyword

note
**pycache**:\_ It is a folder which contains module files
exp. module.cpython-312.pyc
^ ^ ^
| | |
| | python version  
filename compiled python file
