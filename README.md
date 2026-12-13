# SSH Log Analyzer

A small Python script that finds repeated failed SSH logins.

## Problem
Repeated failed logins can be a sign of a brute force attack.

## How it works
It reads `auth.log`, counts failed logins per IP address,
and marks an IP as SUSPICIOUS after 3 or more failures.

## Run
    python3 analyze.py

## Result (sample data)
    203.0.113.5 3 SUSPICIOUS
    198.51.100.7 1 ok

## Limitations
Uses made-up sample logs and does not check the time between attempts.
