Problem Statement
Build a Python program to simulate a Temperature Monitoring System.
The system should:

Accept minimum and maximum temperature limits from the user.
Generate random temperature values (0 to 100°C) every 2 seconds.
Compare generated temperature with user-defined limits.
Display appropriate alert messages based on comparison.

Objectives
IoT-based temperature monitoring.
Implement conditional statements.
Use random number generation.
Implement time delay for real-time simulation.

Technologies Used
Python 3
random module
time module

Approach
Import required modules (random and time).
Accept minimum and maximum temperature limits from user.
Generate random temperature value between 0 and 100.
Compare generated temperature with limits:
If temperature > max limit → Display High Temperature Alert
If temperature < min limit → Display Low Temperature Alert
Otherwise → Display Temperature within acceptable limit
Repeat the process every 2 seconds using time.sleep(2)

Sample output:-
Enter Minimum Temperature Limit: 20
Enter Maximum Temperature Limit: 50

Temperature Monitoring Started...

Current Temperature: 65.34°C
Alert: Temperature is too high
-----------------------------------
Current Temperature: 18.22°C
Alert: Temperature is too low
-----------------------------------
Current Temperature: 35.67°C
Temperature is within acceptable limit
-----------------------------------
