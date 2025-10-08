# A simple toy FTL to explore write amplification.
```
$ python3 gc.py -h
usage: gc.py [-h] blocks op_blocks pages_per_block sim_type sim_time

Toy FTL simulator for write amplification measurements

positional arguments:
  blocks           Number of user blocks
  op_blocks        Number of over-provisioned blocks
  pages_per_block  Pages per block
  sim_type         Simulation type, 0 = random, 1 = sequential
  sim_time         Simulation duration in seconds

options:
  -h, --help       show this help message and exit
```
Estimating random write WA with a "7% OP" configuration:

```
$ python3 gc.py 80 12 64 0 20
Interval host writes: 739686, Induced internal writes 2257355, WA = 4.05
Interval host writes: 739603, Induced internal writes 2302189, WA = 4.11
Interval host writes: 736127, Induced internal writes 2291329, WA = 4.11
Interval host writes: 741875, Induced internal writes 2307856, WA = 4.11
Interval host writes: 737476, Induced internal writes 2294138, WA = 4.11
Interval host writes: 736315, Induced internal writes 2287174, WA = 4.11
Interval host writes: 747917, Induced internal writes 2324407, WA = 4.11
Interval host writes: 736724, Induced internal writes 2291111, WA = 4.11
Interval host writes: 740325, Induced internal writes 2303386, WA = 4.11
Interval host writes: 735030, Induced internal writes 2285450, WA = 4.11
Interval host writes: 731018, Induced internal writes 2275767, WA = 4.11
Interval host writes: 737799, Induced internal writes 2295612, WA = 4.11
Interval host writes: 734830, Induced internal writes 2283986, WA = 4.11
Interval host writes: 736602, Induced internal writes 2292398, WA = 4.11
Interval host writes: 733318, Induced internal writes 2281262, WA = 4.11
Interval host writes: 736599, Induced internal writes 2291753, WA = 4.11
Interval host writes: 733790, Induced internal writes 2279907, WA = 4.11
Interval host writes: 727851, Induced internal writes 2262484, WA = 4.11
Interval host writes: 737640, Induced internal writes 2293465, WA = 4.11
Interval host writes: 729118, Induced internal writes 2266604, WA = 4.11
```
Estimateing sequential WA with a "7% OP" configuration:
```
$ python3 gc.py 80 12 64 1 20
Interval host writes: 2827199, Induced internal writes 0, WA = 1.00
Interval host writes: 2886551, Induced internal writes 0, WA = 1.00
Interval host writes: 2863124, Induced internal writes 0, WA = 1.00
Interval host writes: 2860511, Induced internal writes 0, WA = 1.00
Interval host writes: 2838011, Induced internal writes 0, WA = 1.00
Interval host writes: 2854647, Induced internal writes 0, WA = 1.00
Interval host writes: 2812424, Induced internal writes 0, WA = 1.00
Interval host writes: 2850399, Induced internal writes 0, WA = 1.00
Interval host writes: 2801387, Induced internal writes 0, WA = 1.00
Interval host writes: 2807265, Induced internal writes 0, WA = 1.00
Interval host writes: 2744401, Induced internal writes 0, WA = 1.00
Interval host writes: 2825614, Induced internal writes 0, WA = 1.00
Interval host writes: 2821876, Induced internal writes 0, WA = 1.00
Interval host writes: 2824686, Induced internal writes 0, WA = 1.00
Interval host writes: 2790054, Induced internal writes 0, WA = 1.00
Interval host writes: 2828283, Induced internal writes 0, WA = 1.00
Interval host writes: 2797570, Induced internal writes 0, WA = 1.00
Interval host writes: 2831723, Induced internal writes 0, WA = 1.00
Interval host writes: 2762334, Induced internal writes 0, WA = 1.00
Interval host writes: 2835690, Induced internal writes 0, WA = 1.00
```
