'''IMAGE BRIGHTNESS ADJUSTMENT (Broadcasting)
You are given a grayscale image represented as a 2D NumPy array.
Increase the brightness of the image by adding a constant value (e.g., +50)
using broadcasting. Ensure pixel values do not exceed 255.'''
import numpy as np

import numpy as np
#
# bri=150
#
# arr=np.array([[1,5,4],[8,2,9]])
# print(arr+bri)





'''You receive temperature sensor data as a NumPy array.
Remove all invalid readings where values are less than -10 or greater than 50'''

#arr=np.array([-20,30,55,45,32,60])
#print(arr[(arr>=5 and arr<=50)])
#for i in arr: using list model
    # if(arr<=-10 & arr<==50):
    #     print(arr[i])

'''NORMALIZATION FOR ML MODEL (Vectorization)
Given a dataset (NumPy array), normalize all values between 0 and 1
using min-max normalization.

 Formula: (x - min) / (max - min)'''

# arr=np.array([5,6,4,8])
# a=np.min(arr)
# b=np.max(arr)
# print((arr-a)/(b-a))

'''MULTIPLE STORE SALES ANALYSIS (Axis operations)
You have sales data of 3 stores for 7 days stored in a 2D NumPy array.
Find:
- Total sales per store
- Average sales per day'''

# arr=np.array([[100,200,300,400,500,600,800],[511,945,755,622,461,632,523],[115,461,621,211,546,621,594]])
# a=np.add.reduce(arr,1)
# print(a)
# print(np.mean(a))

'''MATRIX MULTIPLICATION IN RECOMMENDATION SYSTEM
You are given:
- User preference matrix
- Product feature matrix

Perform matrix multiplication to compute recommendation scores.'''

# arr=np.array([[1,2,3],[4,5,6]])
# arr1=np.array([[400,500,600],[100,200,300]])
# print(np.dot(arr,arr1))



'''E-COMMERCE ORDER ANALYSIS (Filtering + Aggregation)
You are given a DataFrame with columns:
["order_id", "customer", "amount", "status"]

Tasks:
- Filter only completed orders
- Calculate total revenue
- Find top 3 highest orders'''



'''EMPLOYEE PERFORMANCE REPORT (GroupBy)
Given a dataset:
["employee", "department", "salary"]

Tasks:
- Find average salary per department
- Find department with highest average salary'''
















