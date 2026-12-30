"""Predict first, then compare answers with the actual drive test."""
from analyze import read_counts, coverage, ratio, main


def ask(question, answer, why):
    print('\n' + question)
    while True:
        try:
            guess = float(input('Your estimate (number only): '))
            break
        except ValueError:
            print('Enter a number, e.g. 85')
    print('Correct.' if abs(guess-answer) < 0.005 else 'Compare your estimate.')
    print(f'Answer: {answer:.2f}. {why}')


bins = read_counts('rsrp.csv')
[(ok, failed)] = read_counts('handovers.csv')
print('01 / Mobility   •   Kathmandu Valley   •   Nepal Telecom')
print('A handover transfers an active connection between cells.')
ask(f'{ok} successful transfers and {failed} failures. How many attempts?', ok+failed,
    'Both success and failure count as attempts. One call can involve several transfers.')
ask('What percentage succeeded?', ratio(ok, ok+failed),
    f'100 × {ok} / {ok+failed}. Compare with the 98% benchmark.')
print('\n02 / Signal strength   •   RSRP means reference signal received power.')
print('Less negative dBm means stronger power. Read each row as a group of measurements.')
for lo, hi, n in bins:
    print(f'{lo:4} to {hi:4} dBm    {n:5} samples')
good, total = coverage(bins, -95)
ask('How many samples are in the three stronger bins at the -95 dBm split?', good,
    'Add the counts, not the rounded percentages.')
ask(f'What percentage of the {total} readings is that?', ratio(good,total),
    'This describes samples along the drive, not the fraction of land covered.')
ask('How many readings change sides if the split moves to -87 dBm?', good-coverage(bins,-87)[0],
    'One whole bin moves. The network itself did not change.')
print('\n03 / Can we estimate at -90 dBm?')
inside = next(n for lo, hi, n in bins if lo < -90 < hi)
lower = coverage(bins, -87)[0]
print(f'Between {ratio(lower,total):.2f}% and {ratio(lower+inside,total):.2f}% fit the data.')
print('We do not know where the readings inside the -95 to -87 bin fall.')
print('Could weak coverage explain the 23 failures? We have no matched events to check.')
print('\n04 / Rebuilding results')
main()
