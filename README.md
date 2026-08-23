# Count-down-program

1. **Input:** The program prompts the user to enter a duration in total seconds.
2. **Countdown Mechanics:** A `for` loop calculates the remaining time on each iteration.
3. **Time Formatting:** Uses integer math (`//` and `%`) to extract **Hours**, **Minutes**, and **Seconds**, formatted cleanly as `HH:MM:SS` using Python f-strings (`:02d`).
4. **Delay:** Uses Python's built-in `time.sleep(1)` module to create a 1-second delay between iterations.
5. **Completion:** Once the loop finishes, a completion message alerts the user that time has expired.
6. the program plays an alert sound when the timer finishes so visitors know about the feature.
