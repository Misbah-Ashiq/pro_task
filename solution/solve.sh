#!/bin/bash
# This is the human golden solution

export $(cat /app/config.txt | xargs)  # Load env variables from config.txt

python /app/app.py
