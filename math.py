# import matplotlib.pyplot as plt
# x=[1,2,3,4,5]
# y=[2,3.5,5,6,7]
# plt.plot(x,y)
# plt.show()


# import matplotlib.pyplot as plt
# x=[10,20,30,40,50]
# y=[65,98,170,220,310]
# plt.xlabel("Overs")
# plt.ylabel("Runs Scored")
# plt.title("Over Wise Runs Scored \n India Vs England")
# plt.plot(x,y,marker='+',markersize='10',markeredgecolor='red')
# plt.show()


# import  matplotlib.pyplot as pl
# import numpy as np
# overRangel1=['1-10','11-20','21-30','31-40','41-50']
# RunsScored1=[65,55,70,50,80]
# pl.bar(overRangel1,RunsScored1,width=[0.1,0.2,0.3,0.4,0.5],color=['pink','gold','brown','silver','magenta'])
# pl.xlabel('Over Interval')
# pl.ylabel('Runs Scored')
# pl.title('India  Scoring')
# pl.show()

# import matplotlib.pyplot as plt
# import numpy as np
# city=['surendnagar','rajkot','surat','than','Limbdi']
# Temp=[42,39,48,46,45]
# plt.barh(city,Temp)
# plt.xlabel("City")
# plt.ylabel("Temp")
# plt.title("City Wise Temperature record")
# plt.show()

# import matplotlib.pyplot as plt
# import numpy as np
# a=[50,60,70,80,90]
# b=[55,65,60,75,96]
# x=np.linspace(1,51,5)
# plt.bar(x,a,width=3,color='pink',label='India')
# plt.bar(x+3,b,width=3,color='b',label='Australia')
# plt.xlabel("Overs")
# plt.ylabel("runs")
# plt.title("India Vs Australia")
# plt.legend()
# plt.show()


# import matplotlib.pyplot as plt
# import numpy as np
# x=np.arange(5)
# y=[5.0,20.0,30.0,35.0,50.0]
# plt.xlim(-2.0,5.0)
# plt.title("Simple bar Chart.")
# plt.bar(x,y)
# plt.show()


# import matplotlib.pyplot as plt
# slices=[50,20,15]
# dept=['Sales','HR','Account']
# cols=['r','y','b']
# exp=[0,0.2,0.3]
# plt.pie(slices,labels=dept,colors=cols,startangle=90,explode=exp,shadow=True,autopct='%1f%%')
# plt.title("KVS")
# plt.legend()
# plt.show()


# import matplotlib.pyplot as pl
# x=range(5)
# y=[20.5,30,28,40,50]
# pl.xticks([0,1,2,3,4])
# pl.bar(x,y,width=0.25)
# pl.show()


# import matplotlib.pyplot as plt
# age=[13,14,25,36,67,38,19]
# years=[0,10,20,30,40,50,60]
# plt.hist(age,bins=years,color='b',histtype='barstacked',edgecolor='red',rwidth=.6)
# plt.xlabel("EMP AGE")
# plt.ylabel("EMP YEARS")
# plt.title("KVS")
# plt.legend()
# plt.show()

# import matplotlib.pyplot as plt
# a=[2,3,4,6,8]
# b=[5,7,8,9,11]
# c=[6,9,10,12,15]
# data=[a,b,c]
# plt.boxplot(data, tick_labels=['series1','series2','series3'],patch_artist=True,notch=True)
# plt.show()  

import matplotlib.pyplot as plt
x=[25,24,23,16,29,36,48]
y=[4,6,10,14,9,7,4]
plt.scatter(x,y,color='r',marker='*')
plt.xlabel("AGE")
plt.ylabel("NO OF EMP")
plt.show()



