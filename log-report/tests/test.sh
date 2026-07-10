#!/bin/bash

# Create verifier logs directory
mkdir -p /logs/verifier

# Run pytest and generate ctrf report
pytest /tests/test_outputs.py --ctrf /logs/verifier/ctrf.json

# Record final score
if [ $? -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
