import numpy
import pandas

np_array = numpy.array([1, 2, 3, 4 ,5])
df = pandas.DataFrame(np_array, columns=['numbers'])
print(df)
print(f'Mean: {df['numbers'].mean()}')
print(f'Standeard Deviation: {df['numbers'].std()}')
print('Shape of DataFrame', df.shape)