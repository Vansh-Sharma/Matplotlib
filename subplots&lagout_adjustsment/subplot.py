#plt.subplot(nrows,ncols,index)
# import matplotlib.pyplot as plt

# x = [2,3,5,6,5]
# y = [10,20,30,40,50]

# plt.subplot(1,2,1) # 1 row , 2column, 1st subplot
# plt.plot(x,y)
# plt.grid(True)

# plt.title('line chart')


# plt.subplots(1,2,2) # 1 row , 2column, 2nd subplot

# plt.bar(x,y)
# plt.title('bar chart')
# # plt.grid(True)

# plt.tight_layout()
# plt.show()


# professional way or recommeded way--------------------> 

import matplotlib.pyplot as plt



# fig,ax= plt.subplots(nrows, ncol,figsize = (width,height))
fig,ax = plt.subplots(1,2, figsize = (10,5))


x = [2,3,4,5,6]
y = [10,20,30,50,10]

ax[0].plot(x,y)
ax[0].set_title('Line chart')

ax[1].bar(x,y)
ax[1].set_title('Bar chart')

plt.tight_layout()

plt.show()
