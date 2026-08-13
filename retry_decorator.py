def retry_kwargs(fun):
    def wrapper(**kwargs):
        max_try = kwargs.pop('max_try', 3)
        for count in range(max_try):
            try:
                print(f"Attempt number : {count+1}" )
                return fun(**kwargs) 
            except Exception as e:
                print(f'Failed : {count+1}')
                if count == max_try-1:
                    print(f"Failed after {max_try} attempts. Error: {e}")
    return wrapper

def retry_args(fun):
    def warpper(*args):
        max_try = args[-1]
        fun_args = args[:-1]
        for count in range(max_try):
            try:
                print(f"Attempt : {count+1}")
                return fun(*fun_args)
            except Exception as e:
                print(f'Failed : {count+1}')
                print(f"Failed after {max_try} attempts. Error: {e}") if count == (max_try-1) else None
    return warpper
            

def retry(fun):
    def wrapper(*args,**kwargs):
        max_try = kwargs.pop('max_try' , 3)
        for count in range(max_try):
            try:
                print(f'Attempt : {count+1}')
                return fun(*args,**kwargs)
            except Exception as e:
                print(f'Failed : {count+1}')
                print(f"Failed after {max_try} attempts. Error: {e}") if count == (max_try-1) else None
    return wrapper
                


@retry_kwargs
def divison(**kwargs):
    val1 = kwargs.get('val1')
    val2 = kwargs.get('val2')
    ans = val1 / val2
    print(f"Divion of {val1} and {val2} : {ans}")


@retry_args
def divison2(*args):
    print(f'Divison of {args[0]} and {args[1]} : {args[0] / args[1]}')
    

@retry
def divison3(*args,**kwargs):
    print(f'Divison of {args[0]} and {args[1]} : {args[0] / args[1]}')

    


@retry_args
def addition(*args):
    print(f'Addition is : {sum(args)}')



if __name__ == '__main__':
    # divison(val1=15,val2=5, max_try=5)
    # divison(val1=15,val2=0, max_try=3)
    # divison2(15,5,3)
    # divison2(15,0,3)
    # addition(1,2,2,"hkhkjh",2)
    divison3(15,5)