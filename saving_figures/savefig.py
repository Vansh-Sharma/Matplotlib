# savefig('folder_name/filename.extension',dpi = value,bbox_inches = 'tight')

import matplotlib.pyplot as plt


x = [2,3,4,5,6]
y = [10,20,30,50,10]
#create plot
plt.plot(x,y,color ='grey',marker = 'o')
plt.title('Simple Line Plot')
plt.xlabel('X Axis')
plt.ylabel('Y Axis')
plt.grid(True)
# plt.savefig('line_plot.png',dpi = 300,bbox_inches ='tight')

plt.show()
