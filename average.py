import pandas
def calculate_average(data_list):
    if not data_list:
        return 0
    df = pandas.Series(data_list)
    return df.mean()

if name == "main":
    print("Average calculation logic loaded successfully.")
    result = calculate_average([10, 20, 30])
    print(f"Test average: {result}")
