def pay_bill(balance: int, bill: int) -> int:
    if balance >= bill:
        message_0 = balance - bill
        return(message_0)
    if bill>balance:
        return(balance) 
        




# do not modify below this line
print(pay_bill(100, 50))
print(pay_bill(100, 100))
print(pay_bill(100, 150))
