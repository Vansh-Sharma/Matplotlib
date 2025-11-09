#plt.plot(x,y , color = 'color name',linestyle = 'line_style', linewidth - value,marker = 'marker symbol' , label = 'label name' )
#plt.xlabel('text')
#plt.ylabel('text')
#plt.title('Sales Data Report')
#plt.legend(loc ='upper left',fontsize = 13 )
#plt.grid(color = 'color',linestyle='style',linewidth = values)
#plt.xlim() limit the range 
#plt.ylim() limit the range
#plt.xticks([replace  list ],[replace by  list])
#plt.yticks([replace  list ],[replace by  list])


import matplotlib.pyplot as plt

month = [1,2 ,3,4]
sales = [2000,4000,1000,6000]

plt.plot(month , sales , color='blue',linestyle='-',linewidth = 1, marker ='o',label = '2025 sales data')
plt.xlabel('Months')
plt.ylabel('Sales per months')

plt.title('Sales Data Report')

plt.legend(loc ='upper left',fontsize = 13 )
plt.grid(color = 'gray',linestyle =':',linewidth = 1)
plt.xlim(1,4)
plt.ylim(1000,6000)
plt.xticks([1,2,3,4],['m1','m2','m3','m4'])
plt.show()


