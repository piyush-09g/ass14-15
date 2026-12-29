Even = lambda no : no % 2 == 0
def main():
    Data = [10,20,3,40,5]
    print("input data is : ",Data)

    fdata = list(filter(Even,Data))
    print("filtered data is:",fdata)
    print(len(fdata))

if __name__ == "__main__" :
    main()