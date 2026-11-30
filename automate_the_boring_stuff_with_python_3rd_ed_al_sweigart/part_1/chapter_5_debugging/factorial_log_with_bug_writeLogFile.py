import logging
logging.basicConfig(
    filename='automate_the_boring_stuff_with_python_3rd_ed_al_sweigart/part_1/chapter_5_debugging/myProgramLog.txt', 
    level=logging.DEBUG, 
    format=' %(asctime)s - %(levelname)s - %(message)s')
logging.debug('Start of program')

def factorial(n):
    logging.debug('Start of factorial(' + str(n) + ')')
    total = 1
    for i in range(n + 1):
        total *= i
        logging.debug('i is ' + str(i) + ', total is ' + str(total))
    logging.debug('End of factorial(' + str(n) + ')')
    return total

print(factorial(5))
logging.debug('End of program')

# Writing to a log file is better as it keeps your console from getting cluttered with messages. 