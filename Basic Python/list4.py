num = 33
is_true = True
my_list = ["python",22,33.4,True,num,is_true,"python","Python"]
# print(type(my_list))
print(my_list)
print(my_list[-1])
my_list.append("NIT")
print(my_list)
my_list.insert(2,"Hello")
print(my_list)
my_list.remove("NIT")
print(my_list)
print(my_list.count("python"))


nums = [3,42,2,1,6,0]
nums.sort(reverse=True)
print(nums)

nums.reverse()
print(nums)