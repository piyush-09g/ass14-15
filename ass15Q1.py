square = lambda no : no * no

def main():
    Data = [10,20,30,40,50]

    print("Input data",Data)

    mdata = list(map(square,Data))
    print("data after map :",mdata)
    
if __name__ == "__main__":
    main()