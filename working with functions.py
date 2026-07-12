# function without parameters
def sara() :
    print("hello im sara,i am programer,can i help you")
sara()
 
#but if we make one function whith argument we shuld use it whith writing in()

def interduce(name):
    if len(name)>2 :
        print(f'hello, i am {name},i use python for programing')

#interduce()
#terminal give error
interduce("koorosh") #or interduce(name="koorosh")

#_________________

stdlist =[]
def make_list(name) :
    #i get the name frome the user ,next i make one new list
    addstd=stdlist.append(name)
    return(addstd)
make_list('ali')
make_list('sina')
make_list('sara')
print(stdlist)
#____________________
#we can write a description inside the function whith two'''
def zojfard(number):
    '''
    tis function determines
    whether a number is even or add.
    '''
    if number%2==0 :
        print(f'{number} zoj ast')
    else:
         print(f'{number} fard ast')
zojfard(11)