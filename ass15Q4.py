from functools import reduce
addition = lambda a,b : a + b

def main():
    Data = [10,20,30,40,50]

    print("Input data is :",Data)

    rdata = reduce(addition,Data)
    print("reduced data is:",rdata)
if __name__ == "__main__":
    main()