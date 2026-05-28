# Assignment Name : NumPy Speed Test
# Description : Compare Python lists vs NumPy arrays with 1M numbers, measure execution time, write 3 observations.
import numpy as np
import time     
# Create a list and a NumPy array with 1 million numbers
python_list = list(range(1, 1000001))
numpy_array = np.array(python_list)
# Measure execution time for Python list
start_time = time.time()
python_sum = sum(python_list)
end_time = time.time()
print(f"Python list sum: {python_sum}, Time taken: {end_time - start_time:.6f} seconds")
# Measure execution time for NumPy array
start_time = time.time()
numpy_sum = np.sum(numpy_array)
end_time = time.time()
print(f"NumPy array sum: {numpy_sum}, Time taken: {end_time - start_time:.6f} seconds")
# Observations:
# 1. NumPy arrays are significantly faster than Python lists for numerical operations due to optimized C and Fortran code.
# 2. The performance difference becomes more pronounced as the size of the data increases, with NumPy showing much better scalability.
# 3. NumPy provides a wide range of built-in functions that are optimized for performance, making it a preferred choice for data analysis and scientific computing tasks.
