def fhelper(ticket_number,index=0):
    if ticket_number == 0:
        return index
    return fhelper(ticket_number // 10,index+1)

def shelper(ticket_number,index,flag=False):
    if ticket_number == 0:
        return True
    else:
        x = ticket_number%10
        if x %2 == 0 and index % 2 ==0 or (x%2!=0 and index%2!=0):
            return shelper(ticket_number//10,index-1,True)
        else:
            return False


def is_winning_ticket(ticket_number):
    length = fhelper(ticket_number)
    return shelper(ticket_number, length-1)
# -----------------------------------------#
# TESTING YOUR CODE                        #
# -----------------------------------------#
# The code below runs only when this file is executed directly.
if __name__ == "__main__":

    # ----------------------------------------------#
    # TESTING YOUR CODE ON VISIBLE TEST CASES       #
    # Run this file and manually check whether      #
    # your function produces the expected output.   #
    # ----------------------------------------------#

    print(is_winning_ticket(2345))
    # Should print: True

    print(is_winning_ticket(3245))
    # Should print: False

    print(is_winning_ticket(2582))
    # Should print: False

    print(is_winning_ticket(7))
    # Should print: False

    print(is_winning_ticket(2))
    # Should print: True

    print(is_winning_ticket(4101))
    # Should print: True

    print(is_winning_ticket(22))
    # Should print: False

    print(is_winning_ticket(23))
    # Should print: True

    print(is_winning_ticket(230))
    # Should print: True

    # -----------------------------------------#
    # ADD YOUR OWN TEST CASES BELOW            #
    # -----------------------------------------#


# -----------------------------------------#
# TESTING ALL TEST CASES                   #
# -----------------------------------------#
# To test your function, type one of the following commands in the terminal:
# python -m pytest tests/test_q5.py
# python3 -m pytest tests/test_q5.py
