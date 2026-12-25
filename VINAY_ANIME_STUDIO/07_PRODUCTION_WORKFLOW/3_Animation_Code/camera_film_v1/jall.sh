#!/bin/bash
cd /home/user/film
for a in "0 1 2 3" "4 5 6 7"; do for i in $a; do python3 join.py chunk $i >log/j$i.log 2>&1 & done; wait; done
python3 join.py final >log/jf.log 2>&1
