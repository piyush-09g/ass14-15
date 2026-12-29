Division = lambda no : (no % 3 == 0) and (no % 5 == 0)

def main():
    Data = [10,20,30,40,50]
    print("input data is : ",Data)

    fdata = list(filter(Division,Data))
    print("filtered data is:",fdata)
if __name__ == "__main__" :
    main()