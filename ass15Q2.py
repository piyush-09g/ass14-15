Even = lambda no : no % 2 == 0

def main():
    Data = [7,20,3,40,5]

    print("input dat :",Data)

    fdata = list(filter(Even,Data))
    print("filtered data is :",fdata)

if __name__ == "__main__":
    main()