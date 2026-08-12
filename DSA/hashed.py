my_list =[[],[],[],[],[],[],[],[],[],[],[],[],[]]
def hashed(value):
    no_of_char =0
    for char in value:
        no_of_char+=ord(char)
    return  no_of_char % 10
def add(value):
    index=hashed(value)
    my_list[index].append(value)


def contains(name):
  index = hashed(name)
  return my_list[index] == name

# def apend(varaible):
#  index=hashed(varaible)
#  my_list[index].append(varaible)

print("'Pete' is in the Hash Table:", contains('Pete'))
print("the ASCII code for value",hashed('Bob'))
add('Struat')
add('bob')
add('Pete')
add('Jones')
add('Lisa')
add('Siri')
print(my_list)