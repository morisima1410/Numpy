# import matplotlib.pyplot as plt
# x=[10,20,30,40]
# y=[50,60,55,14]
# plt.xlabel("Overs")
# plt.ylabel("Scroed")
# plt.title("Overs wise Runs.")
# # plt.plot(x,y,'black',linewidth=5,linestyle='dashed')
# plt.plot(x,y,'red',marker='+',markersize='10',markeredgecolor='black',linestyle='dashed')
# plt.show()


# import matplotlib.pyplot as plt
# import numpy as np
# x=np.arange(5)
# y=[5.0,20.0,30.0,35.0,50.0]
# plt.xlim(-2.0,5.0)
# plt.bar(x,y)
# plt.xlabel("Over")
# plt.ylabel("Runs Scroed")
# plt.title("India's Scroed")
# plt.legend()
# plt.show()



# import matplotlib.pyplot as plt
# x=range(4)
# y=[20.5,30,28,40]
# plt.xticks([0,1,2,3])
# plt.bar(x,y,width=0.25)
# plt.show()



# import matplotlib.pyplot as plt
# age=[22,32,35,45,55,14,26,19,56,44,48,33,38,28]
# years=[0,10,20,30,40,50,60]
# plt.hist(age,bins=years,color='magenta',edgecolor='black',histtype='stepfilled',rwidth=.6)
# plt.xlabel("EMP AGE")
# plt.ylabel("NUMBER OF EMP")
# plt.title("KVS")
# plt.legend()
# plt.show()

# import matplotlib.pyplot as plt
# val1=[2,3,4,6,8]
# val2=[5,7,8,9,11]
# val3=[6,9,10,12,15]
# data=[val1,val2,val3]
# plt.boxplot(data,tick_labels=['series1','series2','series3'],patch_artist=True,notch=True)
# plt.show()


import matplotlib.pyplot as plt
x=[25,24,23,16,29,36,48]
y=[4,6,10,14,9,7,4]
plt.scatter(x,y,color='red',marker='*')
plt.xlabel("AGE")
plt.ylabel("NO OF EMPLOYEE")
plt.savefig('C:\scatter.pdf')
plt.show()
