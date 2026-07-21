#!/bin/bash

# pytest is baked into the environment image (environment/Dockerfile).
#pytest /tests/test_outputs.py -rA
# from harbor documents, i noticed that it has a rule that a ctrf.jsonfile should be created. so im changing pytest command to 
pytest /tests/test_outputs.py -rA --ctrf=/logs/verifier/ctrf.json


# a small fix according to my guess,that harbor is checking '/logs/verifier'	this location for reward file
 
if [ $? -eq 0 ]; then
  #echo 1 > /app/reward.txt
  echo 1 > /logs/verifier/reward.txt
   
else
  #echo 0 > /app/reward.txt
  echo 0 > /logs/verifier/reward.txt
fi


