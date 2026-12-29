from functools import reduce 
sum = lambda a,b : a*b 

def main():
    Data = [89,20,58]
    print("input data is :",Data)

    rdata = reduce(sum,Data)
    print("reduced data is :",rdata)

if __name__ == "__main__":
    main()