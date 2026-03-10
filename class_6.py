# error handling
def err_example_preventive():
    
    stocks = ["AAPL", "MSFT", "TSLA", "UBER", "MS", "GS"]
    while True:    
        index = input("Input the index")
        if int(index) >= len(stocks):
            print("Index out of bounds")
        elif not index.isdigit():
            print("Your input is not a number")
        else:
            print(stocks[int(index)])
        
def err_example_reactive():
    stocks = ["AAPL", "MSFT", "TSLA", "UBER", "MS", "GS"]
    while True:
        index = input("Input the index: ")
        try:
            print(stocks[int(index)])
        except IndexError:
            print("Index out of bounds")
        except ValueError:
            print("Not an integers")