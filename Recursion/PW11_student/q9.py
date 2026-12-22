def create_scroll(first_scroll, second_scroll):
    # WRITE YOUR CODE HERE
    pass


# -----------------------------------------#
# TESTING YOUR CODE                        #
# -----------------------------------------#
# The code below runs only when this file is executed directly.
if __name__ == "__main__":

    # ----------------------------------------------#
    # TESTING YOUR CODE ON SAMPLE TEST CASES        #
    # Run this file and manually check whether      #
    # your function produces the expected output.   #
    # ----------------------------------------------#

    print(create_scroll('aab', 'cck'))
    # Should print: acbk

    print(create_scroll('act', 'sat'))
    # Should print: ascat

    print(create_scroll('sSsiIi', 'tttaAa'))
    # Should print: stia

    print(create_scroll('bcd', 'efg'))
    # Should print: becfdg

    print(create_scroll('vvvv', 'vvvv'))
    # Should print: v

    # -----------------------------------------#
    # ADD YOUR OWN TEST CASES BELOW            #
    # -----------------------------------------#


# -----------------------------------------#
# TESTING ALL TEST CASES                   #
# -----------------------------------------#
# To test your function, type one of the following commands in the terminal:
# python -m pytest tests/test_q9.py
# python3 -m pytest tests/test_q9.py
