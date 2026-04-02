import pandas as pd
import numpy as np

# Problem grading test scores on a curve
random_num_generator = np.random.default_rng(seed=2)
test_scores = random_num_generator.integers(40, 60, 10)
test_scores = pd.Series(test_scores)

school_months = "Sep, Oct, Nov, Dec, Jan, Feb, Mar, Apr, May, Jun"
test_scores.index = school_months.split(",")

print("Initial scores:")
print(test_scores)

# Find difference between mean of scores and 80, and then add that difference to each score
avg_score = test_scores.mean()
print(f"Mean test score: {avg_score}")

curve = 80 - avg_score
print(f"Curve: {curve} \n")

print("New scores:")
test_scores += curve
print(test_scores)

# beyond the excercise:

# Scale using standard deviation
