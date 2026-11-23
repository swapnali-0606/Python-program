class nested:
    def x(name):
        def message():
            return "hello"
        print(message(),name)
    x("mca")
    