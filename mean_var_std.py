import numpy as np

def calculate(list):
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")
    else:
        numpy_array_1d = np.array(list)
        numpy_array_convert = numpy_array_1d.reshape(3, 3)

    mean_rows = np.mean(numpy_array_convert, axis=1)  
    mean_cols = np.mean(numpy_array_convert, axis=0)  
    mean_flattened = np.mean(numpy_array_convert)

    var_rows = np.var(numpy_array_convert, axis=1)  
    var_cols = np.var(numpy_array_convert, axis=0)  
    var_flattened = np.var(numpy_array_convert)

    std_rows = np.std(numpy_array_convert, axis=1)  
    std_cols = np.std(numpy_array_convert, axis=0)  
    std_flattened = np.std(numpy_array_convert)

    max_rows = np.max(numpy_array_convert, axis=1)  
    max_cols = np.max(numpy_array_convert, axis=0)  
    max_flattened = np.max(numpy_array_convert)

    min_rows = np.min(numpy_array_convert, axis=1)  
    min_cols = np.min(numpy_array_convert, axis=0)  
    min_flattened = np.min(numpy_array_convert)

    sum_rows = np.sum(numpy_array_convert, axis=1)  
    sum_cols = np.sum(numpy_array_convert, axis=0)  
    sum_flattened = np.sum(numpy_array_convert)

    calculations = {
       'mean': [mean_cols.tolist(), mean_rows.tolist(), float(mean_flattened)],
       'variance': [var_cols.tolist(), var_rows.tolist(), float(var_flattened)],
       'standard deviation': [std_cols.tolist(), std_rows.tolist(), float(std_flattened)],
       'max': [max_cols.tolist(), max_rows.tolist(), int(max_flattened)],
       'min': [min_cols.tolist(), min_rows.tolist(), int(min_flattened)],
       'sum': [sum_cols.tolist(), sum_rows.tolist(), int(sum_flattened)]
   }


    return calculations