# Cookie Cats A/B Test Analysis Report

## 1. Introduction
This report presents the findings of an A/B test conducted for the mobile puzzle game, Cookie Cats, developed by Tactile Entertainment. The primary objective of this analysis is to determine the optimal placement of the first in-game gate—either at level 30 or level 40—to maximize player retention. Player retention is a critical metric for mobile games, directly impacting long-term engagement and revenue.

## 2. Business Question
**Should the first gate in Cookie Cats be placed at level 30 or level 40 to optimize player retention?**

## 3. Dataset Overview
The dataset comprises information from 90,189 players who installed Cookie Cats during the A/B test period. The key variables in the dataset are:

- `userid`: A unique identifier for each player.
- `version`: Indicates the A/B test group to which a player was assigned. `gate_30` represents the control group (first gate at level 30), and `gate_40` represents the test group (first gate at level 40).
- `sum_gamerounds`: The total number of game rounds played by a player within the first 14 days of installation.
- `retention_1`: A boolean variable indicating whether the player returned to play the game 1 day after installation.
- `retention_7`: A boolean variable indicating whether the player returned to play the game 7 days after installation.

### Dataset Information and Summary Statistics
```
Dataset Info:
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 90189 entries, 0 to 90188
Data columns (total 5 columns):
 #   Column          Non-Null Count  Dtype 
---  ------          --------------  -----
 0   userid          90189 non-null  int64 
 1   version         90189 non-null  object
 2   sum_gamerounds  90189 non-null  int64 
 3   retention_1     90189 non-null  bool  
 4   retention_7     90189 non-null  bool  
dtypes: bool(2), int64(2), object(1)
memory usage: 2.2+ MB
None
Duplicate userids: 0
Summary Statistics:
             userid  sum_gamerounds
count  9.018900e+04    90189.000000
mean   4.998412e+06       51.872457
std    2.883286e+06      195.050858
min    1.160000e+02        0.000000
25%    2.512230e+06        5.000000
50%    4.995815e+06       16.000000
75%    7.496452e+06       51.000000
max    9.999861e+06    49854.000000
Counts by version:
version
gate_30    44700
gate_40    45489
Name: userid, dtype: int64
```

The dataset contains no duplicate user IDs, ensuring each player is uniquely represented. The `sum_gamerounds` column shows a wide range, with a maximum of 49,854 rounds, indicating the presence of outliers or highly engaged players. The two versions, `gate_30` and `gate_40`, have a nearly equal distribution of players, which is crucial for a balanced A/B test.

## 4. Exploratory Data Analysis and Visualizations

### Distribution of Game Rounds by Version
![Distribution of Game Rounds by Version](plots/game_rounds_dist.png)

The box plot above illustrates the distribution of `sum_gamerounds` for both `gate_30` and `gate_40` groups, with extreme outliers (game rounds > 1000) removed for better visualization of the central tendency and spread. Both groups show a similar median number of game rounds, but the `gate_30` group appears to have a slightly higher upper quartile, suggesting potentially higher engagement for some players in this group.

## 5. Retention Analysis and Statistical Testing

### Retention Rates
| Retention Metric | Gate 30 (Control) | Gate 40 (Test) |
| :--------------- | :---------------- | :------------- |
| **1-day Retention** | 44.82%            | 44.23%         |
| **7-day Retention** | 19.02%            | 18.20%         |

From the retention rates, it is observed that both 1-day and 7-day retention are slightly higher for the `gate_30` group compared to the `gate_40` group.

### Chi-Square Test for Retention
To determine if these observed differences are statistically significant, Chi-square tests were performed for both 1-day and 7-day retention.

- **1-day Retention Chi-square p-value:** 0.0755
- **7-day Retention Chi-square p-value:** 0.0016

For 1-day retention, the p-value (0.0755) is greater than the conventional significance level of 0.05, indicating that the observed difference is not statistically significant. However, for 7-day retention, the p-value (0.0016) is well below 0.05, suggesting a statistically significant difference between the two groups.

### Bootstrapping Analysis
To further assess the robustness of the retention differences, bootstrapping was employed. This method involves repeatedly resampling the existing data to create a distribution of possible outcomes, allowing for the calculation of confidence intervals and probabilities.

- **Probability that 1-day retention is greater for gate_30:** 0.9645 (96.45%)
- **Probability that 7-day retention is greater for gate_30:** 0.9992 (99.92%)

These probabilities indicate a very high likelihood that placing the gate at level 30 results in better retention for both 1-day and 7-day periods, with 7-day retention showing a particularly strong effect.

### Bootstrap Difference in 7-day Retention
![Bootstrap Difference in 7-day Retention](plots/bootstrap_7d_diff.png)

The kernel density estimate plot above visualizes the bootstrapped distribution of the percentage difference in 7-day retention between `gate_30` and `gate_40`. The distribution is clearly shifted to the right of zero, reinforcing the conclusion that `gate_30` leads to higher 7-day retention. The red dashed line at zero serves as a reference point, highlighting that the vast majority of the bootstrapped differences are positive.

## 6. Conclusion and Recommendation
Based on the comprehensive A/B test analysis, the following conclusions are drawn:

- **1-day retention** shows a slight, but not statistically significant, advantage for `gate_30`.
- **7-day retention** is **statistically significantly higher** when the first gate is placed at level 30 compared to level 40.
- Bootstrapping analysis strongly supports that `gate_30` leads to better 7-day retention, with a **99.92% probability**.

Therefore, to optimize player retention in Cookie Cats, it is recommended that the **first gate remain at level 30**. Moving the gate to level 40 demonstrably decreases long-term player engagement.

## 7. References
- [Kaggle - Mobile Games A/B Testing](https://www.kaggle.com/datasets/mursideyarkin/mobile-games-ab-testing-cookie-cats)
- [GitHub - Mobile-Games-A-B-Testing-with-Cookie-Cats](https://github.com/ryanschaub/Mobile-Games-A-B-Testing-with-Cookie-Cats/blob/master/cookie_cats.csv)
