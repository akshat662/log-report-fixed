#!/bin/bash

if pytest /tests/test_outputs.py -rA; then
    echo 1 > /app/reward.txt
else
    echo 0 > /app/reward.txt
fi