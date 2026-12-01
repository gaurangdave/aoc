from collections import Counter
import math


def get_id_frequency(id_array):
    frequency_dict = list(dict(Counter(id_array).most_common()).keys())
    return frequency_dict

def map_sanitized_values(value):
    return int(value.strip())


def find_gizmos():
    # step 1: read input.txt in id_array
    with open("input.txt", "r", encoding="utf-8") as file:
        id_array = file.readlines()
    
    # step 2: sanitize the values
    id_array = list(map(map_sanitized_values, id_array))
    
    # step 3 : get frequency counts
    ids_sorted_by_frequency = get_id_frequency(id_array=id_array)
    
    # step 4: get 3 most common ids
    common_ids = ids_sorted_by_frequency[0:3]
    
    # step 5: print the product of the ids
    product = math.prod(common_ids)    
    print(f"***** Product of IDs : {product} *****")
    
    # step 6 : get least common ids
    least_common_ids = ids_sorted_by_frequency[-3:]
    product = math.prod(least_common_ids)
    print(f"***** Product of Least common IDs : {product} *****")
    
if __name__ == "__main__":
    find_gizmos()