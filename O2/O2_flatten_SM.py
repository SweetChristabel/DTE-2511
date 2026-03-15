
def flatten(nested_list):
    result = []
    for i in nested_list:
        if type(i) is list:
            result.extend(flatten(i))
        else:
            result.append(i)
    return result
