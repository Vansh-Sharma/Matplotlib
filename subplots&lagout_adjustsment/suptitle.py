import matplotlib.pyplot as plt

fig,ax = plt.subplots(1,2, figsize = (10,5))


x = [2,3,4,5,6]
y = [10,20,30,50,10]

ax[0].plot(x,y)
ax[0].set_title('Line chart')

ax[1].bar(x,y)
ax[1].set_title('Bar chart')

# fig.suptitle('Comparision of line and Bar Charts')


plt.tight_layout()

plt.show()
