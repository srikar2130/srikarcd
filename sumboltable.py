# Symbol Table using Dictionary

table = {}
next_addr = 1000

while True:
    print("\n1.Insert  2.Search  3.Delete  4.Display  5.Update  6.Exit")

    ch = input("Enter choice: ")

    if ch == '1':
        symbol = input("Symbol: ")
        token_id = int(input("Token ID: "))
        data_type = input("Data Type: ")
        value = input("Value: ")

        table[symbol] = (token_id, data_type, value, next_addr)
        next_addr += 4

        print("Inserted successfully")

    elif ch == '2':
        symbol = input("Symbol to search: ")

        if symbol in table:
            token_id, data_type, value, addr = table[symbol]

            print("\nFound")
            print("Token ID :", token_id)
            print("Type     :", data_type)
            print("Value    :", value)
            print("Address  :", addr)
        else:
            print("Not Found")

    elif ch == '3':
        symbol = input("Symbol to delete: ")

        if symbol in table:
            del table[symbol]
            print("Deleted successfully")
        else:
            print("Not Found")

    elif ch == '4':
        print("\nSymbol Table")
        print("Symbol\tTokenID\tType\tValue\tAddress")

        for symbol, details in table.items():
            token_id, data_type, value, addr = details
            print(f"{symbol}\t{token_id}\t{data_type}\t{value}\t{addr}")

    elif ch == '5':
        symbol = input("Symbol to update: ")

        if symbol in table:
            token_id = int(input("New Token ID: "))
            data_type = input("New Data Type: ")
            value = input("New Value: ")

            old_addr = table[symbol][3]  # keep same address

            table[symbol] = (token_id, data_type, value, old_addr)

            print("Updated successfully")
        else:
            print("Not Found")

    elif ch == '6':
        print("Exiting...")
        break

    else:
        print("Invalid Choice")