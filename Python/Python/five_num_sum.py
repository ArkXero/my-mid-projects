raw_input = input("Welcome to the Five number summary calculator!\n"
                 "\n"   
                 "Enter your data in the format below: \n"
                 "Have a space or comma between every number.\n"
                 "Order does not matter.\n"
                 "\n"
                 "Enter here:\n")

def mean(data_set):
    if isinstance(data_set, str):
        data_num = [float(num) for num in data_set.replace(",", " ").split()]
    elif isinstance(data_set, list):
        data_num = [float(num) for num in data_set]
    else:
        raise ValueError("Input must be a string or a list of numbers")
    data_num.sort()

    n = len(data_num)

    avg_or_mean = sum(data_num) // n
    return avg_or_mean
def minimum(data_set):
    if isinstance(data_set, str):
        data_num = [float(num) for num in data_set.replace(",", " ").split()]
    elif isinstance(data_set, list):
        data_num = [float(num) for num in data_set]
    else:
        raise ValueError("Input must be a string or a list of numbers")
    data_num.sort()

    temp_min = 99999999999999
    for num in data_num:
        if num < temp_min:
            temp_min = num
    final_min = temp_min
    return final_min

def maximum(data_set):
    if isinstance(data_set, str):
        data_num = [float(num) for num in data_set.replace(",", " ").split()]
    elif isinstance(data_set, list):
        data_num = [float(num) for num in data_set]
    else:
        raise ValueError("Input must be a string or a list of numbers")
    data_num.sort()

    temp_max = 0
    for num in data_num:
        if num > temp_max:
            temp_max = num
    final_max = temp_max
    return final_max

def median(data_set):
    if isinstance(data_set, str):
        data_num = [float(num) for num in data_set.replace(",", " ").split()]
    elif isinstance(data_set, list):
        data_num = [float(num) for num in data_set]
    else:
        raise ValueError("Input must be a string or a list of numbers")
    data_num.sort()

    #finding the middle of the list
    n = len(data_num)
    middle = n//2

    # calculations, if-else statement is for even and odd number of data points.
    if n%2 == 0:
        median_value = (data_num[middle-1] + data_num[middle]) /2
    else:
        median_value =data_num[middle]
    return median_value

def quartile_1(data_set):
    #conversion and formatting
    if isinstance(data_set, str):
        data_num = [float(num) for num in data_set.replace(",", " ").split()]
    elif isinstance(data_set, list):
        data_num = [float(num) for num in data_set]
    else:
        raise ValueError("Input must be a string or a list of numbers")
    data_num.sort()

    # finding the middle of the list
    n = len(data_num)
    middle = n // 2

    if n % 2 == 0:
        lower_half = data_num[:middle]
    else:
        lower_half = data_num[:middle]

    lower_half_str = ",".join(map(str, lower_half))
    q1 = median(lower_half)

    return q1

def quartile_3(data_set):
    #conversion and formatting
    if isinstance(data_set, str):
        data_num = [float(num) for num in data_set.replace(",", " ").split()]
    elif isinstance(data_set, list):
        data_num = [float(num) for num in data_set]
    else:
        raise ValueError("Input must be a string or a list of numbers")
    data_num.sort()

    # finding the middle of the list
    n = len(data_num)
    middle = n // 2

    if n % 2 == 0:
        upper_half = data_num[middle:]
    else:
        upper_half = data_num[middle+1:]

    upper_half_str = ",".join(map(str, upper_half))
    q3 = median(upper_half)

    return q3

def outlier_checker(data_set):
    if isinstance(data_set, str):
        data_num = [float(num) for num in data_set.replace(",", " ").split()]
    elif isinstance(data_set, list):
        data_num = [float(num) for num in data_set]
    else:
        raise ValueError("Input must be a string or a list of numbers")
    data_num.sort()
    
    first_q = quartile_1(data_set)
    third_q = quartile_3(data_set)
    
    lower_fence = first_q - 1.5 * (third_q - first_q)
    upper_fence = third_q + 1.5 * (third_q - first_q)
    
    outlier = []
    for num in data_num:
        if num < lower_fence or num > upper_fence:
            outlier.append(num)
    if not outlier:
        print("There are no outliers in your data set.")
    else:
        print("There are outliers in your data set: \n", outlier)
    return outlier 


def five_number_summary(data_set):
    avg = mean(data_set)
    med = median(data_set)
    first_quartile = quartile_1(data_set)
    third_quartile = quartile_3(data_set)
    min = minimum(data_set)
    max = maximum(data_set) 
    outlier_checker(data_set)
    print(f"\n"
          f"Here is you five number summary: \n"
          f"Mean/Average: {avg} \n"
          f"Minimum: {min} \n"
          f"Maximum: {max} \n"
          f"Median: {med} \n"
          f"First quartile: {first_quartile} \n"
          f"Third quartile: {third_quartile} \n"
          f"")
five_number_summary(raw_input)