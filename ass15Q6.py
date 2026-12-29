from functools import reduce

min = lambda a,b : a if a < b else b

def main():
    
    Data = [10,20,30,40,50]

    print("input data is :",Data)

    rdata = (reduce(min,Data))
    print("Minmum data is :",rdata)

if __name__ == "__main__":
    main()