import matplotlib.pyplot as plt
# x =[1,2,3,4]
# y =[10,20, 15 ,23]

# plt.plot(x,y)

# plt.show()


x = ['Mon','Tue','Wed','Thru','Fri','Sat','Sun']  #show x aixs
y = [20,40,30,20,60,10,20] # show y aixs

plt.plot(x,y)
plt.title('Bakery Sales This Week')
plt.xlabel('Day of the Week')
plt.ylabel('Sales Per Day')

plt.show()
