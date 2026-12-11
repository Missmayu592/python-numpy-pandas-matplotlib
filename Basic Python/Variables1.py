import math


val = 2000
rating = 4.9
is_published = True
course_name = "Python Langauge used to handle the backend applications!"
long_msg = """
This 
is 
my multiline
string
data
"""

first = "Pune"
last = "Maharashtra"
full = f"{first} {last}"

print(val,rating,is_published,course_name)
print(long_msg)
print(len(course_name))
print(course_name[0], course_name[-1], course_name[0:4], course_name[0:], course_name[:3], course_name[:])
print(full)
print(f"Upper: {full.upper()}, Lower:{full.lower()}, Strip:{full.strip()}, Rstrip:{full.rstrip()}, Find:{full.find("M")}, Replace:{full.replace("M","H")}")
print("Python" in course_name)
print(course_name.startswith(" Py"))
print(full.capitalize())


x = 1
y = 1.2
z =  3 + 3j
print(z.real)
print(z.imag)
print(type(z))


print(round(44.77))
print(abs(-34.4))

print(bool(""))
print(bool("hi"))
print(bool("False"))
