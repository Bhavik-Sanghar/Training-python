def error_retry(fun):
    print('Start')
    def wrapper(*args):
        max_try = args[0]
        func_args = args[1:]
        print("inside wrap")
        for count in range(max_try):
            try:
                print(f"Attempt number : {count+1}" )
                return fun(func_args) 
            except Exception as e:
                print(f'Failed : {count+1}')
                if count == max_try-1:
                    raise e
    return wrapper

@error_retry
def test_function(val1, val2):
    ans = val1 / val2
    print(ans)


# def test2(*args):
#     for arg in args:
#         print(arg)


test_function(3,15,3)
# if __name__ == '__main__':
#     test_function(max_try=5)
#     # test_function(15,0)
    # test2(5,2,5,5,4)





