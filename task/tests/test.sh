#!/bin/bash

# Create logs directory
mkdir -p /logs/verifier

# Run tests and generate CTRF report
pytest --ctrf /logs/verifier/ctrf.json /tests/test_outputs.py -v

# Write reward based on exit code
if [ $? -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

# Always exit 0 as required by Harbor
exit 0
