def word_distance(first_word, second_word):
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

    print(word_distance('kitten', 'KittEN'))
    # Should print: 0

    print(word_distance('spa ces', 'a ces'))
    # Should print: 2

    print(word_distance('kitten', 'sitting'))
    # Should print: 3

    print(word_distance('xyz', 'abc'))
    # Should print: 3

    print(word_distance('sTaLl', 'StaBle'))
    # Should print: 2

    print(word_distance('abc', 'axbcy'))
    # Should print: 3

    # -----------------------------------------#
    # ADD YOUR OWN TEST CASES BELOW            #
    # -----------------------------------------#


# -----------------------------------------#
# TESTING ALL TEST CASES                   #
# -----------------------------------------#
# To test your function, type one of the following commands in the terminal:
# python -m pytest tests/test_q10.py
# python3 -m pytest tests/test_q10.py
