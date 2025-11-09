#plt.scatter(x,y, color='color_name', marker ='marker style',label='label_name')
import matplotlib.pyplot as plt

# hours_studies = [1,2,3,4,5,6,7,8]
# exam_scores = [23,45,56,67,78,89,90,100]

# #scatter plot

# plt.scatter(hours_studies,exam_scores, color ='black',marker = 'o',label = 'Student Data')

# plt.xlabel('Hours studies')
# plt.ylabel('Exam Score')
# plt.title('relationship between study time and exam score')
# plt.legend()
# plt.grid(True)
# plt.show()


#camparision between two classes 
import matplotlib.pyplot as plt


plt.scatter([12,4,3],[20,30,50],color ='blue',marker = 'o',label = 'Class A')
plt.scatter([2,5,13],[20,40,50],color ='orange',marker = 'o',label = 'Class B')

plt.xlabel('Hours studies')
plt.ylabel('Exam Score')
plt.title('camparision between two classes')
plt.legend()
plt.grid(True)
plt.show()
