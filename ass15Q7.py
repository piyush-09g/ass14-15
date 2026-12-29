string = lambda str : len(str) >= 5 
def main():
    
    Data = ["abc","pool","marvellous"]

    print("input data is :",Data)

    fdata = list(filter(string,Data))
    print("Minmum data is :",fdata)

if __name__ == "__main__":
    main()