from functools import reduce

max = lambda a,b : a if a > b else b

def main():
    
    Data = [10,20,30,40,50]

    print("input data is :",Data)

    rdata = (reduce(max,Data))
    print("reduced data is :",rdata)

if __name__ == "__main__":
    main()