# Cookie Cats A/B Test Analysis

## Project Overview
This project analyzes the results of an A/B test for the mobile puzzle game **Cookie Cats**. The goal is to determine whether moving the first "gate" (a point where players are forced to wait or make a purchase) from level 30 to level 40 impacts player retention.

## Business Question
**Should the first gate in Cookie Cats be placed at level 30 or level 40 to optimize player retention?**

## Dataset
- **Source:** Kaggle - Mobile Games A/B Testing
- **Sample Size:** 90,189 players
- **Variables:**
  - `userid`: Unique identifier for each player.
  - `version`: Whether the player was in the control group (`gate_30`) or the test group (`gate_40`).
  - `sum_gamerounds`: Number of game rounds played by the player during the first 14 days after installation.
  - `retention_1`: Did the player come back and play 1 day after installing?
  - `retention_7`: Did the player come back and play 7 days after installing?

## Key Findings
| Metric | Gate 30 (Control) | Gate 40 (Test) | P-Value | Recommendation |
| :--- | :--- | :--- | :--- | :--- |
| **1-day Retention** | 44.82% | 44.23% | 0.0755 | Not Statistically Significant (at 0.05) |
| **7-day Retention** | 19.02% | 18.20% | 0.0016 | **Statistically Significant** |

### Statistical Analysis
- **Chi-Square Test:** The difference in 7-day retention is highly significant (p < 0.01), while the 1-day retention difference is marginal (p = 0.07).
- **Bootstrapping:** There is a **99.9% probability** that 7-day retention is higher when the gate is at level 30.

## Conclusion
Moving the gate from level 30 to level 40 **decreased** 7-day retention. To maximize long-term player engagement, the gate should remain at **level 30**.

## Visualizations

### Distribution of Game Rounds by Version
![Distribution of Game Rounds by Version](plots/game_rounds_dist.png)

This box plot illustrates the distribution of game rounds played by players in both the control (gate at level 30) and test (gate at level 40) groups. We can observe the median and spread of game rounds for each version, helping to identify any immediate differences in player engagement.

### Bootstrap Difference in 7-day Retention
![Bootstrap Difference in 7-day Retention](plots/bootstrap_7d_diff.png)

This kernel density estimate plot shows the distribution of the difference in 7-day retention between the gate_30 and gate_40 versions, obtained through bootstrapping. The red dashed line at zero helps visualize whether the difference is positive (gate_30 has higher retention) or negative (gate_40 has higher retention).

## Project Structure
- `data/`: Contains the raw dataset.
- `analysis.py`: Python script for data processing, statistical testing, and bootstrapping.
- `plots/`: Visualizations of the results.

## How to Run
1. Install dependencies: `pip install pandas numpy scipy matplotlib seaborn`
2. Run the analysis: `python analysis.py`
