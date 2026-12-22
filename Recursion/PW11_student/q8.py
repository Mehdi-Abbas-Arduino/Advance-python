def pop_bubbles(bubbles, min_group_size):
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

    print(pop_bubbles('acccbba', 3))
    # Should print: abba

    print(pop_bubbles('abbbaa', 3))
    # Should print: (blank line)

    print(pop_bubbles('dddde', 3))
    # Should print: e

    print(pop_bubbles('aabba', 2))
    # Should print: a

    print(pop_bubbles('aabbbaacd', 3))
    # Should print: cd

    # -----------------------------------------#
    # ADD YOUR OWN TEST CASES BELOW            #
    # -----------------------------------------#


# -----------------------------------------#
# TESTING ALL TEST CASES                   #
# -----------------------------------------#
# To test your function, type one of the following commands in the terminal:
# python -m pytest tests/test_q8.py
# python3 -m pytest tests/test_q8.py
