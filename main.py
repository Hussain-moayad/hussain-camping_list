camping_list = ["sleeping bag", "flashlight", "camp stove", "first aid kit"]
me = camping_list[-1]

friend = camping_list[1]

print(me)

print(friend)

camping_list.extend(["water bottle"])

me = camping_list[-1]

print (me)

camping_list.insert(-1 , "tent")

print('this item is deleted  ' + camping_list.pop(0))  # Remove "sleeping bag" (index 0)

camping_list.pop(0)  # Remove "tent" (index -2)

print(camping_list)
