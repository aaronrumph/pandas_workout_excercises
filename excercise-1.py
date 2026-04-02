# Test Scores
import pandas as pd
import numpy as np

# choosing seed so consistent between runs
random_num_generator = np.random.default_rng(seed=100)
test_scores = random_num_generator.integers(70, 100, 10)
test_scores = pd.Series(test_scores)

school_months = "Sep, Oct, Nov, Dec, Jan, Feb, Mar, Apr, May, Jun"
test_scores.index = school_months.split(",")

# Questions:

# What is the student's average test score for the entire year
yearly_average = test_scores.mean()
print(f"Yearly average: {yearly_average}")

# What is the student's average test score during the first half of the year? Second half?
first_half_avg = test_scores.iloc[:5].mean()
second_half_avg = test_scores.iloc[5:].mean()
print(f"First half average: {first_half_avg}")
print(f"Second half average: {second_half_avg}")

# Did the student improve in second half, if so, by how much?
difference_in_avgs = second_half_avg - first_half_avg
print(f"Improvement: {difference_in_avgs:.2f} per test")
