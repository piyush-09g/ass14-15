Odd = lambda no : no % 2 != 0

def main():
    Data = [3,13,22,24,50,77]

    print("input data is :",Data)

    fdata = list(filter(Odd,Data))
    print("filtered data is:",fdata)
if __name__ == "__main__":
    main()