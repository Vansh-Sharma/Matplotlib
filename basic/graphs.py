#bar charts --------------------->\
    
#plt.bar(x, height, color = 'color name', width = value , label ='label name')
# import matplotlib.pyplot as plt

# product = ['A','B','C','D']
# sales = [1000,1500,800,1200]

# plt.bar(product ,sales ,color='orange',label = 'sales 2025')
# plt.xlabel('Product')
# plt.ylabel('Sales')
# plt.title('Product Sale Comparison')
# plt.legend()
# plt.show()


#pie charts -------------------------->

#plt.pie( values , labels=label_list , colors=color_list, autopct='%1.1f%%')
# import matplotlib.pyplot as plt

# regions = ['North','South','East','West']
# revenue = [3000,4000,5000,1000]

# plt.pie(revenue,labels = regions , colors = ['orange','skyblue','gold','green'],autopct = '%1.1f%%' )
# plt.legend()
# plt.title('Revenue Contribution By Region')
# plt.show()

#histograms charts
    
#plt.hist(data,bins = number_of_bins, color='colorname',edgecolor='black')

import matplotlib.pyplot as plt
scores = [23,43,64,65,34,57,76,87,65,34,65,23,75,87,65,78,98,78,67]
plt.hist(scores,bins=5 ,color='green',edgecolor = 'black')

plt.xlabel('Score Range')
plt.ylabel('Number of students')
plt.title('Student data')
plt.legend()
plt.show()