
# Detect Missing Values
import numpy as np
a = np.array([1,2,np.nan,3,np.nan])
print(np.isnan(a))

# Counting Missing Values 
print(np.isnan(a).sum())

# Removing Missing Values
clean_a = a[~np.isnan(a)]
print(clean_a)

# Replace Missing Values
a = np.array([1,2,np.nan,3,np.nan])
b = np.nan_to_num(a,nan=100)
print(b)

#infinate Value
arr = np.array([1,2,np.inf,4,5,-np.inf,7])
print(np.isinf(arr))

clean_arr = np.nan_to_num(arr,posinf=100,neginf=-100)
print(clean_arr)


#                       Replace NaN with Mean / Median

arr = np.array([1, np.nan,2,3,np.nan,5])
mean = np.nanmean(arr)
# Find Mean
arr = np.where(np.isnan(arr),mean,arr)
# np.where(condition, x, y) → if condition is True → take x, else → take y
print(arr)


arr = np.array([1, np.nan,2,3,np.nan,5])
median = np.nanmedian(arr)  # For Median Value
print(median)
arr = np.where(np.isnan(arr),median,arr)
# np.where(condition, x, y) → if condition is True → take x, else → take y
print(arr)